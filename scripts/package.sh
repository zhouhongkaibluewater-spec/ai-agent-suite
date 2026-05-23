#!/bin/bash
# Package the AI Agent Automation Suite for distribution

set -e

VERSION="1.0.0"
PACKAGE_NAME="ai-agent-suite-v${VERSION}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_DIR="$(dirname "$SCRIPT_DIR")"
OUTPUT_DIR="${BASE_DIR}/dist"

echo "=== Packaging AI Agent Automation Suite v${VERSION} ==="
echo ""

# Ensure output directory exists
mkdir -p "${OUTPUT_DIR}"

# Create a clean staging directory
STAGING_DIR="/tmp/${PACKAGE_NAME}"
rm -rf "${STAGING_DIR}"
mkdir -p "${STAGING_DIR}"

# Copy all files
echo "Copying files..."
cp -r "${BASE_DIR}/prompts"     "${STAGING_DIR}/prompts"
cp -r "${BASE_DIR}/workflows"   "${STAGING_DIR}/workflows"
cp -r "${BASE_DIR}/skills"      "${STAGING_DIR}/skills"
cp -r "${BASE_DIR}/docs"        "${STAGING_DIR}/docs"
cp    "${BASE_DIR}/README.md"   "${STAGING_DIR}/README.md"

# Remove any .gitkeep or hidden files
find "${STAGING_DIR}" -name '.gitkeep' -delete 2>/dev/null || true
find "${STAGING_DIR}" -name '*.DS_Store' -delete 2>/dev/null || true

# Count contents
echo ""
echo "Contents:"
echo "  Prompts:  $(find ${STAGING_DIR}/prompts -name '*.md' | wc -l)"
echo "  Workflows: $(find ${STAGING_DIR}/workflows -name '*.json' | wc -l)"
echo "  Skills:   $(find ${STAGING_DIR}/skills -name '*.yaml' | wc -l)"
echo "  Docs:     $(find ${STAGING_DIR}/docs -name '*.md' | wc -l)"

# Create ZIP
echo ""
echo "Creating ZIP archive..."
cd /tmp
zip -r "${OUTPUT_DIR}/${PACKAGE_NAME}.zip" "${PACKAGE_NAME}" > /dev/null 2>&1

# Create tar.gz as well
echo "Creating tar.gz archive..."
tar -czf "${OUTPUT_DIR}/${PACKAGE_NAME}.tar.gz" -C /tmp "${PACKAGE_NAME}"

# Clean up
rm -rf "${STAGING_DIR}"

# Calculate sizes
ZIP_SIZE=$(du -h "${OUTPUT_DIR}/${PACKAGE_NAME}.zip" | cut -f1)
TAR_SIZE=$(du -h "${OUTPUT_DIR}/${PACKAGE_NAME}.tar.gz" | cut -f1)

echo ""
echo "=== Packaging Complete ==="
echo "  ZIP:    ${OUTPUT_DIR}/${PACKAGE_NAME}.zip (${ZIP_SIZE})"
echo "  Tar.gz: ${OUTPUT_DIR}/${PACKAGE_NAME}.tar.gz (${TAR_SIZE})"
echo ""
echo "Ready for distribution."
