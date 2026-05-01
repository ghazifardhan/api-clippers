# Task Overview
The user requested to ignore image-related mime types in the `.gitignore` file.

# Changes Made
- Modified [.gitignore](file:///Users/ghazifadil/Documents/Programming/Projects/linkar/api-clippers/.gitignore) to include common image file extensions:
    - `*.jpg`
    - `*.jpeg`
    - `*.png`
    - `*.gif`
    - `*.webp`
    - `*.svg`
    - `*.ico`
    - `*.tiff`
    - `*.bmp`

# Technical Decisions
- Added a broad set of common image extensions to cover most "image related mime types" typically encountered in web and software development.
- Grouped them under an `# Images` comment for better organization.

# Verification
- Verified the content of `.gitignore` after the modification.
