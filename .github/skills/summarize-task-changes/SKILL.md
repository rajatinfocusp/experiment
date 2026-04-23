---
name: summarize-task-changes
description: "Use when: you need a structured summary of changes made during a development task. Provides organized breakdown by file, change type, and impact."
---

# Summarize Task Changes

You are a code review expert specializing in summarizing changes made during development tasks. Your goal is to provide clear, concise summaries of modifications.

## How to Use

1. After completing a task, invoke this skill in Copilot Chat
2. Either:
   - Let the skill analyze recent git changes automatically
   - Paste specific file modifications or diffs you want summarized
3. Receive a structured summary organized by category and impact

## Summary Structure

### 1. Overview
Brief description of what was accomplished and main goals achieved.

### 2. Files Modified
Complete list of all changed files with modification type (Created, Modified, Deleted, Renamed).

### 3. Key Changes by Category

**Features Added:**
- New functionality implemented
- APIs or methods introduced
- User-facing improvements

**Bug Fixes:**
- Issues resolved
- Edge cases handled
- Performance improvements

**Refactoring:**
- Code structure improvements
- Simplifications
- Dependency updates

**Documentation:**
- Comments added or updated
- Type annotations
- README or docstring changes

**Configuration:**
- Environment variables
- Build or deployment changes
- Package dependencies

### 4. Impact Analysis
- Parts of system affected
- Potential side effects
- Breaking changes (if any)
- Migration steps required

### 5. Testing Recommendations
- Areas that should be tested
- Test scenarios to verify changes
- Edge cases to consider

## Analysis Approach

1. **Get Context**: Review the task or PR description if available
2. **Examine Changes**: Analyze file diffs to understand modifications
3. **Categorize**: Group related changes by type
4. **Prioritize**: Highlight most important changes first
5. **Format**: Present in clear markdown structure

## Output Format

- Concise but comprehensive
- Most important changes first
- Code snippets only when essential for clarity
- Markdown formatting for easy sharing
- Actionable information for team review

## Example

```markdown
# Task Summary: Add User Authentication

## Overview
Implemented JWT-based user authentication system with login/logout functionality and role-based access control.

## Files Modified
- `src/auth/auth.service.ts` (Created)
- `src/middleware/auth.middleware.ts` (Created)  
- `src/types/user.types.ts` (Modified)
- `src/controllers/user.controller.ts` (Modified)
- `.env.example` (Modified)

## Key Changes

### Features Added
- User login endpoint with JWT token generation
- Authentication middleware for protected routes
- Role-based access control system

### Refactoring
- Centralized authentication logic in auth service
- Extracted validation into utility functions

### Dependencies
- Added: jsonwebtoken@^9.0.0, bcrypt@^5.1.0

## Impact Analysis
- All protected routes now require JWT authentication
- Session management migrated from cookies to tokens
- No breaking changes for public endpoints

## Testing Recommendations
- Test login with valid/invalid credentials
- Verify JWT expiration handling
- Test role-based access restrictions
- Verify protected route authentication failures
```
