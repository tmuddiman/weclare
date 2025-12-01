#!/usr/bin/env python3
"""
Chapter 7 Quiz Results Analyzer

This script processes JSON files downloaded from student quiz submissions
and generates a summary report and CSV file for easy grading.

Usage:
    python analyze_quiz_results.py [folder_with_json_files]

Example:
    python analyze_quiz_results.py ./quiz_submissions/
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
import csv


def load_quiz_results(folder_path):
    """Load all JSON quiz results from a folder."""
    results = []
    folder = Path(folder_path)

    if not folder.exists():
        print(f"❌ Folder not found: {folder_path}")
        return results

    json_files = list(folder.glob("*.json"))

    if not json_files:
        print(f"⚠️  No JSON files found in {folder_path}")
        return results

    print(f"📁 Found {len(json_files)} quiz submission(s)")

    for json_file in json_files:
        try:
            with open(json_file, 'r') as f:
                data = json.load(f)
                results.append(data)
                print(f"  ✓ Loaded: {json_file.name}")
        except json.JSONDecodeError:
            print(f"  ✗ Error reading: {json_file.name}")
        except Exception as e:
            print(f"  ✗ Error: {json_file.name} - {e}")

    return results


def generate_summary_report(results):
    """Generate a text summary report."""
    if not results:
        return "No results to analyze."

    report = []
    report.append("=" * 70)
    report.append("CHAPTER 7 QUIZ RESULTS SUMMARY")
    report.append("=" * 70)
    report.append(f"\nTotal Submissions: {len(results)}")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("\n" + "-" * 70 + "\n")

    # Individual student results
    for idx, result in enumerate(results, 1):
        student = result.get('student', {})
        total_score = result.get('totalScore', {})
        scores = result.get('scores', [])
        submitted_at = result.get('submittedAt', 'Unknown')

        report.append(f"Student #{idx}")
        report.append(f"  Name: {student.get('name', 'Unknown')}")
        report.append(f"  Class: {student.get('class', 'Unknown')}")
        report.append(f"  Submitted: {submitted_at}")
        report.append(f"  Total Score: {total_score.get('correct', 0)}/{total_score.get('total', 0)} " +
                     f"({calculate_percentage(total_score)})")
        report.append(f"\n  Section Breakdown:")

        for score in scores:
            trial_name = score.get('trial', 'Unknown')
            trial_score = score.get('score', {})
            correct = trial_score.get('correct', 0)
            total = trial_score.get('total', 0)
            percentage = calculate_percentage(trial_score)
            report.append(f"    • {trial_name}: {correct}/{total} ({percentage})")

        report.append("\n" + "-" * 70 + "\n")

    # Class statistics
    report.append("CLASS STATISTICS")
    report.append("-" * 70)

    total_scores = [r.get('totalScore', {}) for r in results]
    avg_correct = sum(s.get('correct', 0) for s in total_scores) / len(results)
    avg_total = total_scores[0].get('total', 0) if total_scores else 0
    avg_percentage = (avg_correct / avg_total * 100) if avg_total > 0 else 0

    report.append(f"Average Score: {avg_correct:.1f}/{avg_total} ({avg_percentage:.1f}%)")

    # Highest and lowest scores
    if total_scores:
        scores_with_names = [(r.get('student', {}).get('name', 'Unknown'),
                              r.get('totalScore', {}).get('correct', 0),
                              r.get('totalScore', {}).get('total', 0)) for r in results]
        scores_with_names.sort(key=lambda x: x[1], reverse=True)

        highest = scores_with_names[0]
        lowest = scores_with_names[-1]

        report.append(f"\nHighest Score: {highest[0]} - {highest[1]}/{highest[2]} " +
                     f"({highest[1]/highest[2]*100:.1f}%)")
        report.append(f"Lowest Score: {lowest[0]} - {lowest[1]}/{lowest[2]} " +
                     f"({lowest[1]/lowest[2]*100:.1f}%)")

    # Section analysis
    report.append("\n" + "-" * 70)
    report.append("SECTION PERFORMANCE ANALYSIS")
    report.append("-" * 70)

    section_stats = calculate_section_statistics(results)
    for section, stats in section_stats.items():
        report.append(f"\n{section}:")
        report.append(f"  Average: {stats['avg_correct']:.1f}/{stats['total']} " +
                     f"({stats['avg_percentage']:.1f}%)")
        report.append(f"  Highest: {stats['highest']}/{stats['total']}")
        report.append(f"  Lowest: {stats['lowest']}/{stats['total']}")

    report.append("\n" + "=" * 70)

    return "\n".join(report)


def calculate_percentage(score_dict):
    """Calculate percentage from score dictionary."""
    correct = score_dict.get('correct', 0)
    total = score_dict.get('total', 1)
    return f"{(correct / total * 100):.1f}%" if total > 0 else "0%"


def calculate_section_statistics(results):
    """Calculate statistics for each section."""
    section_stats = {}

    for result in results:
        scores = result.get('scores', [])
        for score in scores:
            section = score.get('trial', 'Unknown')
            section_score = score.get('score', {})
            correct = section_score.get('correct', 0)
            total = section_score.get('total', 0)

            if section not in section_stats:
                section_stats[section] = {
                    'scores': [],
                    'total': total
                }

            section_stats[section]['scores'].append(correct)

    # Calculate averages
    for section, data in section_stats.items():
        scores = data['scores']
        data['avg_correct'] = sum(scores) / len(scores) if scores else 0
        data['avg_percentage'] = (data['avg_correct'] / data['total'] * 100) if data['total'] > 0 else 0
        data['highest'] = max(scores) if scores else 0
        data['lowest'] = min(scores) if scores else 0

    return section_stats


def export_to_csv(results, output_file='quiz_results.csv'):
    """Export results to CSV file for spreadsheet analysis."""
    if not results:
        print("No results to export.")
        return

    # Determine all section names
    sections = []
    if results:
        scores = results[0].get('scores', [])
        sections = [s.get('trial', f'Section{i}') for i, s in enumerate(scores)]

    # Create CSV
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Name', 'Class', 'Total Score', 'Total Possible', 'Percentage', 'Submitted At']
        fieldnames.extend([f'{section} Score' for section in sections])
        fieldnames.extend([f'{section} Total' for section in sections])

        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for result in results:
            student = result.get('student', {})
            total_score = result.get('totalScore', {})
            scores = result.get('scores', [])

            row = {
                'Name': student.get('name', 'Unknown'),
                'Class': student.get('class', 'Unknown'),
                'Total Score': total_score.get('correct', 0),
                'Total Possible': total_score.get('total', 0),
                'Percentage': f"{(total_score.get('correct', 0) / total_score.get('total', 1) * 100):.1f}%",
                'Submitted At': result.get('submittedAt', 'Unknown')
            }

            for score in scores:
                section = score.get('trial', 'Unknown')
                section_score = score.get('score', {})
                row[f'{section} Score'] = section_score.get('correct', 0)
                row[f'{section} Total'] = section_score.get('total', 0)

            writer.writerow(row)

    print(f"\n✅ CSV exported to: {output_file}")


def main():
    """Main function."""
    print("\n📊 Chapter 7 Quiz Results Analyzer")
    print("=" * 70 + "\n")

    # Get folder path from command line or use current directory
    folder_path = sys.argv[1] if len(sys.argv) > 1 else '.'

    # Load results
    results = load_quiz_results(folder_path)

    if not results:
        print("\n❌ No quiz results found. Please check the folder path.")
        print("\nUsage: python analyze_quiz_results.py [folder_with_json_files]")
        return

    # Generate and save summary report
    report = generate_summary_report(results)

    report_file = 'quiz_summary_report.txt'
    with open(report_file, 'w') as f:
        f.write(report)

    print(f"\n✅ Summary report saved to: {report_file}")

    # Export to CSV
    export_to_csv(results)

    # Display summary
    print("\n" + "=" * 70)
    print("QUICK SUMMARY")
    print("=" * 70)
    print(f"Total Submissions: {len(results)}")

    total_scores = [r.get('totalScore', {}) for r in results]
    avg_correct = sum(s.get('correct', 0) for s in total_scores) / len(results)
    avg_total = total_scores[0].get('total', 0) if total_scores else 0
    avg_percentage = (avg_correct / avg_total * 100) if avg_total > 0 else 0

    print(f"Class Average: {avg_correct:.1f}/{avg_total} ({avg_percentage:.1f}%)")
    print("\n✨ Analysis complete!")
    print(f"\nFiles generated:")
    print(f"  • {report_file} (detailed report)")
    print(f"  • quiz_results.csv (spreadsheet data)")
    print("\n")


if __name__ == "__main__":
    main()
