#!/usr/bin/env python3
"""Safely update the solar project page and homepage card."""

import argparse
import re
import shutil
import sys
import tempfile
from datetime import datetime
from pathlib import Path


def replace_once(text, old, new, label):
    pattern = r"\s+".join(re.escape(part) for part in old.split())
    matches = list(re.finditer(pattern, text))

    if len(matches) != 1:
        raise ValueError(
            f"{label}: expected exactly one match, found {len(matches)}"
        )

    match = matches[0]
    return text[:match.start()] + new + text[match.end():]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true",
                        help="Apply changes; otherwise perform a dry run.")
    args = parser.parse_args()

    repo = Path(__file__).resolve().parent
    page = repo / "projects/solar-forecast/index.html"
    home = repo / "index.html"

    edits = {
        page: [
            (
                'content="A study of German solar power forecasting using DWD radiation measurements, gradient boosting, prediction intervals and temporal drift."',
                'content="An analysis of German solar generation using measured solar radiation, machine learning, prediction intervals and temporal drift."'
            ),
            (
                "<title>Solar Forecasting — Abraham Lemashon</title>",
                "<title>Estimating German Solar Output — Abraham Lemashon</title>"
            ),
            (
                '<p class="eyebrow">RESEARCH PROJECT / 001</p>',
                '<p class="eyebrow">CASE STUDY / 001</p>'
            ),
            (
                "<h1>Predicting<br>German solar <em>output.</em></h1>",
                "<h1>Estimating<br>German solar <em>output.</em></h1>"
            ),
            (
                "How well can hourly solar output in Germany be predicted from meteorological radiation measurements — and how reliable are the resulting prediction intervals?",
                "How accurately does measured solar radiation explain hourly solar output in Germany — and how reliably do the resulting prediction intervals describe observed generation?"
            ),
            (
                '<span class="metric-label">R²</span>',
                '<span class="metric-label">Daytime R²</span>'
            ),
            (
                'data-tooltip="Coefficient of determination on the unseen test years 2018 and 2019."',
                'data-tooltip="Coefficient of determination on daytime observations from the unseen test years 2018 and 2019."'
            ),
            (
                "This project investigates both predictive accuracy and the reliability of uncertainty estimates using historical German solar generation and weather data.",
                "This project investigates how accurately measured solar radiation explains German solar generation and how reliably uncertainty intervals describe the observed data."
            ),
            (
                "Measurements retrieved using the wetterdienst package and averaged across stations.",
                "Measurements retrieved using the wetterdienst package and averaged across five stations."
            ),
            (
                "Measurements retrieved using the wetterdienst package and averaged across five stations.",
                "Measurements retrieved using the wetterdienst package and averaged across five stations."
            ),
            (
                "An important preprocessing step was correcting a one-hour timestamp offset. DWD hourly radiation sums were stamped at the end of the hour, whereas OPSD observations were stamped at the beginning. A lag-correlation analysis identified the appropriate alignment.",
                "DWD hourly radiation sums are timestamped at the end of the measurement interval, whereas OPSD observations are timestamped at the beginning. The radiation series was shifted by one hour to align the measurement intervals. The lag-correlation analysis supports this alignment: correlation peaks at 0.9798 at zero lag."
            ),
            (
                "Correcting the timestamp offset reduced the error of the simplest proportional model by approximately 30%.",
                "Correcting the timestamp offset reduced the proportional model's RMSE by 29.86% across all test hours, from 0.0460 to 0.0322."
            ),
            (
                "The radiation-to-output relationship changes across the observation period. The annual ratio falls overall from 0.2183 in 2015 to 0.1963 in 2019.",
                "The yearly radiation-to-output ratio is relatively stable from 2015 to 2017 (0.2183, 0.2159 and 0.2163). It then declines to 0.2082 in 2018 and 0.1963 in 2019 — approximately 4% and 9% below the 2015–2017 mean, respectively."
            ),
            (
                'alt="Yearly radiation-to-output ratio showing an overall decline from 2015 to 2019, with a small increase from 2016 to 2017."',
                'alt="Yearly radiation-to-output ratio, relatively stable from 2015 to 2017 and declining in 2018 and 2019."'
            ),
            (
                "A proportional model fitted on 2015–2016 increasingly over-predicts output in subsequent years. Its mean residual (observed minus predicted) reaches −0.0194 in 2019.",
                "A proportional model fitted on 2015–2016 is nearly unbiased in 2017 (mean residual +0.0008), but increasingly over-predicts output thereafter. Its mean residual (observed minus predicted) reaches −0.0081 in 2018 and −0.0194 in 2019."
            ),
            (
                "The results demonstrate predictive potential, but several limitations constrain their interpretation.",
                "The results show how well measured weather explains solar output, but several limitations constrain their interpretation."
            ),
            (
                '<ul class="limitations-list">',
                '<ul class="limitations-list">\n'
                '          <li>\n'
                '            The model uses measured radiation from the same hour. It\n'
                '            estimates output conditional on observed weather; it is\n'
                '            not a forecast of future solar generation.\n'
                '          </li>'
            ),
            (
                "A natural next step would be to investigate more spatially representative meteorological inputs, improve interval calibration and evaluate adaptive retraining strategies.",
                "Further work could investigate more spatially representative meteorological inputs, improve interval calibration, evaluate adaptive retraining strategies and test genuine forecasting using weather forecasts available at prediction time."
            ),
        ],
        home: [
            (
                "<h3>Solar Forecasting</h3>",
                "<h3>Solar Output Estimation</h3>"
            ),
            (
                "A study of German solar power prediction using DWD radiation measurements, gradient boosting, prediction intervals, and temporal model drift.",
                "An analysis of how measured solar radiation explains German solar generation, including uncertainty intervals and temporal model drift."
            ),
        ],
    }

    originals = {}
    patched = {}

    try:
        for path, replacements in edits.items():
            if not path.is_file():
                raise FileNotFoundError(path)

            original = path.read_text(encoding="utf-8")
            updated = original

            for number, (old, new) in enumerate(replacements, 1):
                updated = replace_once(
                    updated, old, new, f"{path.name}, edit {number}"
                )

            originals[path] = original
            patched[path] = updated

    except (ValueError, FileNotFoundError) as error:
        sys.exit(f"PATCH ABORTED: {error}\nNo files were changed.")

    print("All replacements matched exactly once.")
    for path in patched:
        print(f"  Validated: {path.relative_to(repo)}")

    if not args.apply:
        print("\nDRY RUN: no files changed.")
        print("Review complete. Apply with: python3 patch_solar_page.py --apply")
        return

    backup_dir = repo / "backups" / (
        "solar-page-" + datetime.now().strftime("%Y%m%d-%H%M%S")
    )
    backup_dir.mkdir(parents=True, exist_ok=False)

    temporary = {}

    try:
        for path, original in originals.items():
            backup = backup_dir / path.relative_to(repo)
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, backup)

            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=path.parent,
                delete=False
            ) as file:
                file.write(patched[path])
                temporary[path] = Path(file.name)

        for path, temp_path in temporary.items():
            temp_path.replace(path)

    except Exception as error:
        for path, original in originals.items():
            path.write_text(original, encoding="utf-8")
        for temp_path in temporary.values():
            temp_path.unlink(missing_ok=True)
        sys.exit(f"PATCH FAILED; original files restored: {error}")

    print("\nPATCH APPLIED.")
    print("Backups:", backup_dir)
    for path in patched:
        print("Updated:", path.relative_to(repo))


if __name__ == "__main__":
    main()
