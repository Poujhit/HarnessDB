"""
Pytest  - 
"""

import datetime
import platform
import subprocess


def get_openclaw_version():
    """ OpenClaw """
    try:
        result = subprocess.run(
            ["openclaw", "--version"], capture_output=True, text=True, timeout=10
        )
        return result.stdout.strip()
    except Exception:
        return "Unknown"


def get_openviking_version():
    """ OpenViking """
    # Method 1: Try to import openviking module directly
    try:
        import openviking

        version = getattr(openviking, "__version__", None)
        if version and version != "0.0.0+unknown":
            return version
    except Exception:
        pass

    # Method 2: Try to use ov CLI
    try:
        result = subprocess.run(["ov", "--version"], capture_output=True, text=True, timeout=10)
        version = result.stdout.strip()
        if version and version != "0.0.0+unknown":
            return version
    except Exception:
        pass

    # Method 3: Try to get version from pip show
    try:
        result = subprocess.run(
            ["pip", "show", "openviking"], capture_output=True, text=True, timeout=10
        )
        for line in result.stdout.split("\n"):
            if line.startswith("Version:"):
                version = line.split(":", 1)[1].strip()
                if version and version != "0.0.0+unknown":
                    return version
    except Exception:
        pass

    # Method 4: Try to get version from git
    try:
        import os

        project_dir = os.environ.get("PROJECT_DIR", "/root/project/OpenViking")
        if os.path.exists(os.path.join(project_dir, ".git")):
            result = subprocess.run(
                ["git", "describe", "--tags", "--always"],
                cwd=project_dir,
                capture_output=True,
                text=True,
                timeout=10,
            )
            version = result.stdout.strip()
            if version:
                return f"dev-{version}"
    except Exception:
        pass

    return "Unknown"


def pytest_html_report_title(report):
    """"""
    report.title = "OpenClaw + OpenViking "


def pytest_html_results_summary(prefix, summary, postfix):
    """ - """
    openclaw_version = get_openclaw_version()
    openviking_version = get_openviking_version()
    test_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    os_info = f"{platform.system()} {platform.release()}"

    prefix.extend(
        [
            '<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; border-radius: 8px; margin-bottom: 20px;">',
            '<h1 style="color: white; margin: 0; font-size: 28px;">OpenClaw + OpenViking </h1>',
            '<p style="color: rgba(255,255,255,0.9); margin: 10px 0 0 0; font-size: 16px;"></p>',
            "</div>",
            '<div style="background: #f8f9fa; padding: 15px; border-radius: 6px; margin-bottom: 20px;">',
            '<h3 style="margin-top: 0; color:
            '<table style="width: 100%; border-collapse: collapse; margin-top: 10px;">',
            '<tr><td style="padding: 8px; border-bottom: 1px solid
            f'<tr><td style="padding: 8px; border-bottom: 1px solid
            f'<tr><td style="padding: 8px; border-bottom: 1px solid
            f'<tr><td style="padding: 8px; border-bottom: 1px solid
            f'<tr><td style="padding: 8px; border-bottom: 1px solid
            '<tr><td style="padding: 8px;"><strong> </strong></td><td style="padding: 8px;">OpenClaw CLI (--session-id)</td></tr>',
            "</table>",
            "</div>",
            '<h2 style="color:
            '<div style="background: #f8f9fa; padding: 15px; border-radius: 6px; margin: 15px 0;">',
            '<p style="margin: 0 0 10px 0; font-size: 14px;"> OpenClaw  OpenViking </p>',
            '<ul style="margin: 0; padding-left: 20px; font-size: 14px;">',
            '<li style="margin: 5px 0;"> </li>',
            '<li style="margin: 5px 0;"> //</li>',
            '<li style="margin: 5px 0;"> assemble() </li>',
            '<li style="margin: 5px 0;"> compact() </li>',
            '<li style="margin: 5px 0;">  session recall </li>',
            '<li style="margin: 5px 0;"> memory_recall </li>',
            '<li style="margin: 5px 0;"> ov_archive_expand </li>',
            '<li style="margin: 5px 0;"> session </li>',
            "</ul>",
            "</div>",
            '<hr style="margin: 25px 0; border: none; border-top: 1px solid #e0e0e0;">',
        ]
    )


def pytest_html_results_table_header(cells):
    """"""
    cells.insert(2, '<th style="width: 35%;"> </th>')


def pytest_html_results_table_row(report, cells):
    """ - """
    description = ""

    test_descriptions = {
        "test_memory_write_basic_info": "A",
        "test_memory_write_rich_info": "B",
        "test_memory_read_verify": "",
        "test_memory_update_verify": "",
        "test_memory_delete_verify": "",
        "test_memory_persistence_group_a": "-A",
        "test_memory_persistence_group_b": "-B",
        "test_memory_persistence_group_c": "-C",
        "test_memory_update_overwrite_group_a": "-A3031+8",
        "test_memory_update_overwrite_group_b": "-B2627+11",
        "test_memory_update_overwrite_group_c": "-C3233+5",
        "test_skill_experience_group_a": "-A",
        "test_skill_experience_group_b": "-B",
        "test_skill_experience_group_c": "-C",
        "test_skill_log_group_a": "-AOpenClawmemory-openviking inject",
        "test_skill_log_group_b": "-BOpenClawmemory-openviking inject",
        "test_skill_log_group_c": "-COpenClawmemory-openviking inject",
        "test_long_term_target_group_a": "-A50",
        "test_long_term_target_group_b": "-B50OpenClaw",
        "test_long_term_target_group_c": "-C50OpenViking",
        "test_summary_generation_group_a": "-AOpenViking++",
        "test_summary_generation_group_b": "-BOpenClaw++",
        "test_summary_generation_group_c": "-COpenViking++",
        "test_auto_session_basic": "Session IDsession_idSession ID",
        "test_custom_session_prefix": "Session IDsession_idSession",
        "test_memory_v2_preferences": "Memory V2//commitpreferences",
        "test_memory_v2_entities": "Memory V2////commitentities",
        "test_memory_v2_events": "Memory V2commitevents",
        "test_memory_v2_profile": "Memory V2commitprofile.md",
        "test_memory_v2_skills": "Memory V2(Agent scope)Docker/K8s/CI-CDcommitagent memories/skills",
        "test_memory_v2_tools": "Memory V2(Agent scope)Git/Jenkins/Prometheuscommitagent memories/tools",
        "test_assemble_replays_archive_summary": "assemble()commitarchivesessionarchive summary",
        "test_compact_produces_archive_on_threshold": "compact()archive++",
        "test_cross_session_recall_works": "session recallsession Acommit+session Brecall+",
        "test_memory_recall_explicit_search": "memory_recallcommit+session",
        "test_archive_expand_restores_details": "ov_archive_expandcommitarchive",
        "test_session_isolation_no_cross_contamination": "sessionsession Asession B",
    }

    for test_name, desc in test_descriptions.items():
        if test_name in report.nodeid:
            description = desc
            break

    cells.insert(
        2,
        f'<td style="max-width: 450px; word-wrap: break-word; font-size: 13px; line-height: 1.5;">{description}</td>',
    )
