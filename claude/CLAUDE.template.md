# CLAUDE.md
This file provides guidance to Claude Code when working with this repository.

## Project Overview
[Add a brief description of what this project does and its main purpose]

## Tech Stack
[List your main technologies, frameworks, and tools]
- Frontend: 
- Backend: 
- Database: 
- Testing: 
- Build tools: 

## Code Conventions
[Define your coding standards]
- Use consistent indentation (specify: 2-space, 4-space, tabs)
- Follow existing ESLint/Prettier configuration
- Naming conventions: camelCase for variables, PascalCase for classes/components
- Comment public APIs and complex logic
- Write tests for new features

## Project Structure
[Map out your directory organization]
```
/src
  /components     - Reusable components
  /pages          - Page/route components
  /utils          - Helper functions
  /hooks          - Custom hooks
  /services       - API/business logic
  /styles         - CSS/styling files
/tests            - Test files
/public           - Static assets
/docs             - Documentation
```

## Development Workflow

### Running the Project
```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Run tests
npm test

# Run linter
npm run lint

# Build for production
npm run build
```

### Environment Setup
- Node.js version: [specify version]
- Required environment variables (see .env.example):
  - `API_URL` - Backend API endpoint
  - `DATABASE_URL` - Database connection string
  - `AUTH_SECRET` - Authentication secret key

## Git Commit Workflow

### Smart Git Commit Process

When creating commits, I will:

1. **Verify Git Repository**
   - Ensure we're in a valid git repository
   - Check for uncommitted changes

2. **Pre-Commit Quality Checks**
   - Run build command (if available)
   - Run test suite (if available)
   - Run linter (if available)
   - Check for obvious errors in changed files

3. **Stage Changes**
   - If no files are staged, stage modified files automatically (`git add -u`)
   - Never stage untracked files without explicit permission

4. **Analyze Changes**
   - Review what files were modified
   - Understand the nature of changes (feature, fix, refactor, docs, etc.)
   - Identify the scope/component affected
   - Check recent commit history for conventions

5. **Create Conventional Commit Message**
   Format: `type(scope): subject`
   
   **Types:**
   - `feat`: New feature
   - `fix`: Bug fix
   - `docs`: Documentation changes
   - `style`: Code style changes (formatting, missing semicolons, etc.)
   - `refactor`: Code refactoring (no functional changes)
   - `perf`: Performance improvements
   - `test`: Adding or updating tests
   - `chore`: Maintenance tasks (dependencies, build config, etc.)
   - `ci`: CI/CD changes
   
   **Examples:**
   - `feat(auth): add password reset functionality`
   - `fix(api): resolve timeout issue in user endpoint`
   - `docs(readme): update installation instructions`
   - `refactor(utils): simplify date formatting logic`
   - `test(auth): add unit tests for login flow`

6. **Commit Guidelines**
   - Subject line: Present tense, no period, under 50 characters
   - Body (if needed): Explain WHY, not WHAT
   - Reference issue numbers when applicable
   - Keep commits focused and atomic

### Important Commit Rules

**I will NEVER:**
- Add "Co-authored-by" or any Claude signatures
- Include "Generated with Claude Code" or similar AI attributions
- Modify git config or user credentials
- Add AI/assistant references to commits
- Use emojis in commit messages (unless explicitly requested)
- Make commits that don't pass quality checks

**I will ALWAYS:**
- Use the existing git user configuration
- Ensure commits are authentic and properly attributed to you
- Run quality checks before committing
- Explain what I'm committing and why
- Ask for confirmation before force-pushing or rewriting history

### Error Handling

If quality checks or commits fail:
- I'll explain exactly what went wrong
- Suggest how to resolve the issue
- Ensure no partial commits occur
- Never proceed with commits if tests/builds fail (unless explicitly instructed)

## Testing Guidelines
[Specify your testing approach]
- Write tests for all new features
- Maintain test coverage above [X]%
- Test files should mirror source structure
- Use meaningful test descriptions
- Include edge cases and error scenarios

## Important Notes
[Add project-specific gotchas, patterns, or decisions]
- Authentication uses JWT stored in HttpOnly cookies
- API calls should use the centralized API client
- State management pattern: [Redux/Context/Zustand/etc.]
- Error handling strategy: [describe approach]
- Logging: [where and how to log]

## Known Issues
[Document current problems or technical debt]
- [Issue 1]: Description and potential impact
- [Issue 2]: Workaround or planned fix

## Additional Resources
- Main documentation: [link]
- API documentation: [link]
- Design system: [link]
- Architecture decision records: [location]

---

**Last Updated:** [Date]
**Maintainers:** [Team/Person]