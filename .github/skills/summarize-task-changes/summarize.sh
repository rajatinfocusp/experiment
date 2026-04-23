#!/bin/bash

# Summarize Task Changes - Terminal Script
# Usage: ./summarize.sh [base-branch] [head-branch]
# Example: ./summarize.sh main feature/my-feature
# If no branches specified, uses git diff against staged/unstaged changes

set -e

BASE_BRANCH="${1:-.}"
HEAD_BRANCH="${2:-HEAD}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Colors for output
BOLD='\033[1m'
BLUE='\033[0;34m'
GREEN='\033[0;32m'
NC='\033[0m' # No Color

echo -e "${BOLD}${BLUE}=== Task Changes Summary ===${NC}\n"

# Function to get list of changed files
get_changed_files() {
    if [ "$BASE_BRANCH" = "." ]; then
        # If no branch specified, show staged and unstaged changes
        git diff --name-only --cached
        git diff --name-only
    else
        # Compare two branches
        git diff --name-only "$BASE_BRANCH...$HEAD_BRANCH"
    fi | sort | uniq
}

# Function to categorize change type
get_change_type() {
    local file=$1
    if git ls-files --error-unmatch "$file" 2>/dev/null; then
        echo "Modified"
    else
        if git diff --cached --name-only | grep -q "^$file$"; then
            echo "Modified"
        else
            echo "Modified"
        fi
    fi
}

# Get file changes
CHANGED_FILES=$(get_changed_files)

if [ -z "$CHANGED_FILES" ]; then
    echo "No changes found."
    exit 0
fi

# Count changes by type
CREATED_COUNT=$(echo "$CHANGED_FILES" | wc -l)
MODIFIED_COUNT=0
DELETED_COUNT=0

# Determine if files were created, modified, or deleted
for file in $CHANGED_FILES; do
    if ! git ls-files --error-unmatch "$file" 2>/dev/null; then
        ((DELETED_COUNT++))
    else
        ((MODIFIED_COUNT++))
    fi
done

# Print overview
echo -e "${BOLD}Overview${NC}"
echo "Total files changed: $CREATED_COUNT"
echo ""

# Print files modified
echo -e "${BOLD}Files Changed${NC}"
echo "$CHANGED_FILES" | while read -r file; do
    if [ -f "$file" ]; then
        LINES=$(git diff "$BASE_BRANCH" -- "$file" 2>/dev/null | grep -c '^+' || echo "?")
        echo "  • $file (+$LINES lines)"
    elif git diff --cached --name-only | grep -q "^$file$"; then
        LINES=$(git diff --cached "$file" | grep -c '^+' || echo "?")
        echo "  • $file (staged, +$LINES lines)"
    else
        echo "  • $file (deleted)"
    fi
done
echo ""

# Print diff summary
echo -e "${BOLD}Statistics${NC}"
if [ "$BASE_BRANCH" = "." ]; then
    STATS=$(git diff --stat --cached && git diff --stat)
else
    STATS=$(git diff --stat "$BASE_BRANCH...$HEAD_BRANCH")
fi

if [ -n "$STATS" ]; then
    echo "$STATS" | tail -1
else
    echo "No diff available"
fi
echo ""

# Print detailed changes
echo -e "${BOLD}Detailed Changes${NC}"
echo -e "${GREEN}(Showing first 100 lines of diff)${NC}\n"

if [ "$BASE_BRANCH" = "." ]; then
    (git diff --cached && git diff) | head -100
else
    git diff "$BASE_BRANCH...$HEAD_BRANCH" | head -100
fi

echo ""
echo -e "${GREEN}To view full diff, run:${NC}"
if [ "$BASE_BRANCH" = "." ]; then
    echo "  git diff --stat && git diff"
else
    echo "  git diff --stat $BASE_BRANCH...$HEAD_BRANCH"
    echo "  git diff $BASE_BRANCH...$HEAD_BRANCH"
fi
