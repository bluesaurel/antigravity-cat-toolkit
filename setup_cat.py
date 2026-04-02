import os
import shutil

# --- Configuration ---
PACKAGES_DIR = "packages"
TARGET_DIR = ".agents"
WORKFLOWS_DIR = os.path.join(TARGET_DIR, "workflows")

def setup():
    """
    Antigravity Cat-Toolkit Season 2: Automatic Installer for Human and AI.
    안티그래비티 6대 패키지를 연구실 환경(.agents/)으로 자동 배포합니다.
    """
    print("🐾 Antigravity Cat-Toolkit Season 2: Initializing Setup...")

    # 1. Ensure directories exist
    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)
        print(f"Created {TARGET_DIR} directory.")
    if not os.path.exists(WORKFLOWS_DIR):
        os.makedirs(WORKFLOWS_DIR)
        print(f"Created {WORKFLOWS_DIR} directory.")

    # 2. Iterate through packages
    if not os.path.exists(PACKAGES_DIR):
        print(f"❌ Error: {PACKAGES_DIR} directory not found.")
        return

    for package_name in os.listdir(PACKAGES_DIR):
        package_path = os.path.join(PACKAGES_DIR, package_name)
        if not os.path.isdir(package_path):
            continue

        # Skip metadata files (like README.md in the packages root)
        if package_name.endswith(".md"):
            continue

        print(f"📦 Processing: {package_name}...")

        # Copy SKILL.md -> .agents/cat-{type}-skill.md
        skill_src = os.path.join(package_path, "SKILL.md")
        if os.path.exists(skill_src):
            # Extract simple name (e.g., antigravity-cat-bridge -> bridge)
            short_name = package_name.replace("antigravity-cat-", "")
            skill_dest = os.path.join(TARGET_DIR, f"cat-{short_name}-skill.md")
            shutil.copy2(skill_src, skill_dest)
            print(f"   - Deployed Skill: {skill_dest}")

        # Copy workflows/*.md -> .agents/workflows/
        workflows_src = os.path.join(package_path, "workflows")
        if os.path.exists(workflows_src):
            for wf_file in os.listdir(workflows_src):
                if wf_file.endswith(".md"):
                    wf_src = os.path.join(workflows_src, wf_file)
                    # Prefix the workflow file for consistency
                    short_name = package_name.replace("antigravity-cat-", "")
                    wf_dest = os.path.join(WORKFLOWS_DIR, f"cat-{wf_file}")
                    shutil.copy2(wf_src, wf_dest)
                    print(f"   - Deployed Workflow: {wf_dest}")

        # Copy specific config (e.g., cat-swarm config.json)
        if "cat-swarm" in package_name:
            config_src = os.path.join(package_path, "config.json")
            if os.path.exists(config_src):
                config_dest = os.path.join(TARGET_DIR, "cat-swarm-config.json")
                shutil.copy2(config_src, config_dest)
                print(f"   - Deployed Config: {config_dest}")

        # Copy special assets (e.g., Cat-Proof mods)
        if "cat-proof" in package_name:
            mods_src = os.path.join(package_path, "STRUCTURED_MODS.md")
            if os.path.exists(mods_src):
                mods_dest = os.path.join(TARGET_DIR, "cat-proof-mods.md")
                shutil.copy2(mods_src, mods_dest)
                print(f"   - Deployed Mods Guide: {mods_dest}")

    print("\n✅ Antigravity Toolkit Season 2 successfully deployed to .agents/.")
    print("🐾 Ready for autonomous operation! 🚀🛡️✨")

if __name__ == "__main__":
    setup()
