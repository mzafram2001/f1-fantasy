import os
import json
import re
from datetime import datetime

DATA_DIR = "data"
README_PATH = "README.md"


def get_round_files(season_dir, is_latest_season=False):
    files = [
        f
        for f in os.listdir(season_dir)
        if f.startswith("round_") and f.endswith(".json")
    ]
    if not files:
        return None, None

    files.sort()

    if is_latest_season and len(files) > 1:
        base_file = os.path.join(season_dir, files[-2])
        latest_file = os.path.join(season_dir, files[-1])
        return base_file, latest_file

    return os.path.join(season_dir, files[-1]), None


def has_round_points(round_data):
    """Comprueba si la ronda ya tiene puntos registrados en pista."""
    if not round_data:
        return False

    point_keys = (
        "Round_Fantasy_Points",
        "Race_Points",
        "Qualifying_Points",
        "Sprint_Points",
    )
    for group in ("Drivers", "Teams"):
        for item in round_data.get(group, []):
            for key in point_keys:
                try:
                    if abs(float(item.get(key) or 0)) > 0:
                        return True
                except (ValueError, TypeError):
                    continue
    return False


def format_percentage(val):
    try:
        return f"{int(float(val) * 100)}%"
    except (ValueError, TypeError):
        return "0%"


def build_circuit_img(circuit_svg, width=56, height=40):
    """Genera el HTML del circuito adaptado a modo claro/oscuro en GitHub."""
    if not circuit_svg:
        return ""

    norm_path = circuit_svg.replace("\\", "/")
    dirname, filename = os.path.split(norm_path)

    # Si Svg_Path ya incluye black-outline o white-outline, subimos un nivel
    if os.path.basename(dirname) in ("black-outline", "white-outline"):
        base_dir = os.path.dirname(dirname)
    else:
        base_dir = dirname

    black_path = f"{base_dir}/black-outline/{filename}".lstrip("/")
    white_path = f"{base_dir}/white-outline/{filename}".lstrip("/")

    has_black = os.path.exists(black_path)
    has_white = os.path.exists(white_path)

    if has_black and has_white:
        return (
            f" <picture>"
            f"<source media='(prefers-color-scheme: dark)' srcset='{white_path}'>"
            f"<source media='(prefers-color-scheme: light)' srcset='{black_path}'>"
            f"<img src='{black_path}' width='{width}' height='{height}' align='center'>"
            f"</picture>"
        )

    # Fallback si solo existe una versión o la ruta original
    fallback = (
        black_path if has_black
        else white_path if has_white
        else norm_path if os.path.exists(norm_path)
        else None
    )
    if fallback:
        return f" <img src='{fallback}' width='{width}' height='{height}' align='center'>"

    return ""


def generate_season_markdown(base_json_path, latest_json_path=None, is_latest_season=False):
    with open(base_json_path, "r", encoding="utf-8") as f:
        base_data = json.load(f)

    latest_data = None
    if latest_json_path and os.path.exists(latest_json_path):
        with open(latest_json_path, "r", encoding="utf-8") as f:
            latest_data = json.load(f)

    base_drivers_map = {
        d.get("Driver_Code"): d for d in base_data.get("Drivers", [])
    }
    base_teams_map = {
        t.get("Team_Code"): t for t in base_data.get("Teams", [])
    }

    latest_drivers_map = (
        {d.get("Driver_Code"): d for d in latest_data.get("Drivers", [])}
        if latest_data
        else {}
    )
    latest_teams_map = (
        {t.get("Team_Code"): t for t in latest_data.get("Teams", [])}
        if latest_data
        else {}
    )

    # Si el último archivo ya tiene puntos (ej. Abu Dhabi), usamos sus metadatos y parrilla.
    # Si no tiene puntos aún (pre-carrera), mantenemos los metadatos de la ronda anterior.
    primary_data = latest_data if has_round_points(latest_data) else base_data

    team_code_map = {
        t.get("Team_Name"): t.get("Team_Code", "unk").lower()
        for t in base_data.get("Teams", [])
    }
    if latest_data:
        team_code_map.update({
            t.get("Team_Name"): t.get("Team_Code", "unk").lower()
            for t in latest_data.get("Teams", [])
        })

    def get_best_val(item_code, key, preferred_map, fallback_map, default=0, is_market_data=False):
        preferred_item = preferred_map.get(item_code, {})
        fallback_item = fallback_map.get(item_code, {})

        val = preferred_item.get(key)
        if val is not None and val != "" and not (is_market_data and (val == 0 or val == 0.0)):
            return val

        fb_val = fallback_item.get(key)
        if fb_val is not None and fb_val != "":
            return fb_val

        return default

    meta = primary_data.get("Meta", {})
    season = meta.get("Season", meta.get("season", "N/A"))
    race_id = meta.get("Race_Id", meta.get("race_id", 0))
    event_name = meta.get("Event_Name")
    circuit = meta.get("Circuit") or {}
    circuit_svg = circuit.get("Svg_Path")

    drivers = primary_data.get("Drivers", [])
    sorted_drivers = sorted(
        drivers,
        key=lambda x: get_best_val(
            x.get("Driver_Code"),
            "Season_Fantasy_Points",
            latest_drivers_map,
            base_drivers_map,
            default=0,
        ),
        reverse=True,
    )

    teams = primary_data.get("Teams", [])
    sorted_teams = sorted(
        teams,
        key=lambda x: get_best_val(
            x.get("Team_Code"),
            "Season_Fantasy_Points",
            latest_teams_map,
            base_teams_map,
            default=0,
        ),
        reverse=True,
    )

    open_attr = " open" if is_latest_season else ""
    event_suffix = f" · {event_name}" if event_name else ""
    circuit_img = build_circuit_img(circuit_svg, width=56, height=40)

    md = [
        f"<details{open_attr}>",
        f"<summary><b>🏎️ {season} Season — Round {race_id:02d}{event_suffix}</b>{circuit_img}</summary>",
        "",
        "#### 👤 Drivers Standings",
        "",
        "| Driver | Total fantasy pts | Value | Selected % |",
        "| :--- | :--- | :--- | :--- |",
    ]

    for d in sorted_drivers:
        d_code = d.get("Driver_Code", "unk")
        team = get_best_val(d_code, "Team_Name", latest_drivers_map, base_drivers_map, "N/A")

        season_pts = get_best_val(d_code, "Season_Fantasy_Points", latest_drivers_map, base_drivers_map)
        val = get_best_val(d_code, "Value", latest_drivers_map, base_drivers_map, is_market_data=True)
        sel = format_percentage(
            get_best_val(d_code, "Selected_Percentage", latest_drivers_map, base_drivers_map, is_market_data=True)
        )

        raw_t_code = get_best_val(d_code, "Team_Code", latest_drivers_map, base_drivers_map, default=None)
        if raw_t_code and raw_t_code != "N/A":
            t_code = raw_t_code.lower()
        else:
            t_code = team_code_map.get(team, "unk")

        svg_driver_path = f"src/drivers/{d_code.lower()}-{t_code}-{season}.svg"
        if not os.path.exists(svg_driver_path):
            svg_driver_path = "src/drivers/default.svg"

        img_driver = f"<img src='{svg_driver_path}' width='44' height='32' align='center'>"

        md.append(f"| {img_driver} | {season_pts} pts | ${val}M | {sel} |")

    md.extend(
        [
            "",
            "#### 🏢 Constructors Standings",
            "",
            "| Team | Total fantasy pts | Value | Selected % |",
            "| :--- | :--- | :--- | :--- |",
        ]
    )

    for t in sorted_teams:
        t_code = t.get("Team_Code", "unk")

        season_pts = get_best_val(t_code, "Season_Fantasy_Points", latest_teams_map, base_teams_map)
        val = get_best_val(t_code, "Value", latest_teams_map, base_teams_map, is_market_data=True)
        sel = format_percentage(
            get_best_val(t_code, "Selected_Percentage", latest_teams_map, base_teams_map, is_market_data=True)
        )

        svg_path = f"src/constructors/{t_code.lower()}-{season}.svg"
        if not os.path.exists(svg_path):
            svg_path = "src/constructors/default.svg"

        img_team = f"<img src='{svg_path}' width='44' height='32' align='center'>"

        md.append(f"| {img_team} | {season_pts} pts | ${val}M | {sel} |")

    md.extend(["", "</details>", ""])
    return "\n".join(md)


def update_readme():
    if not os.path.exists(DATA_DIR):
        print(f"Directory '{DATA_DIR}' not found.")
        return

    seasons = [
        s
        for s in os.listdir(DATA_DIR)
        if os.path.isdir(os.path.join(DATA_DIR, s)) and s.isdigit()
    ]

    if not seasons:
        print("No season directories found in data/.")
        return

    seasons.sort(reverse=True)

    summary_blocks = []
    for idx, season in enumerate(seasons):
        season_dir = os.path.join(DATA_DIR, season)
        is_latest = (idx == 0)

        base_file, latest_file = get_round_files(season_dir, is_latest_season=is_latest)

        if base_file:
            block = generate_season_markdown(
                base_file,
                latest_json_path=latest_file,
                is_latest_season=is_latest,
            )
            summary_blocks.append(block)

    full_summary_md = "\n\n".join(summary_blocks)

    if not os.path.exists(README_PATH):
        print(f"'{README_PATH}' not found.")
        return

    with open(README_PATH, "r", encoding="utf-8") as f:
        readme_content = f.read()

    summary_pattern = r"(<!-- SEASONS_SUMMARY_START -->)(.*?)(<!-- SEASONS_SUMMARY_END -->)"
    if re.search(summary_pattern, readme_content, flags=re.DOTALL):
        readme_content = re.sub(
            summary_pattern, f"\\1\n{full_summary_md}\n\\3", readme_content, flags=re.DOTALL
        )

    today_str = datetime.now().strftime("%Y-%m-%d")
    checked_pattern = r"(<!-- LAST_CHECKED_START -->)(.*?)(<!-- LAST_CHECKED_END -->)"
    if re.search(checked_pattern, readme_content, flags=re.DOTALL):
        readme_content = re.sub(
            checked_pattern, f"\\1Last checked: {today_str}\\3", readme_content, flags=re.DOTALL
        )

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("README.md updated successfully!")


if __name__ == "__main__":
    update_readme()
