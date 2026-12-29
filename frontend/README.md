# SDC frontend (ops console)

React 19, TypeScript and Vite. Tests use Vitest and React Testing Library. Linting uses oxlint.

```bash
npm install
npm run dev          # http://localhost:5173; proxies /api to the backend on :8000
npm test             # run the tests once (npm run test:watch for watch mode)
npm run lint
npm run build        # runs the type check, then the production build
```

- `src/api/`: typed client for the backend. `types.ts` mirrors `backend/src/sdc/schemas.py`.
- `src/components/`: `BreakList` and `RunPanel` (the triage view and the approval gate).
- `src/test/`: test setup and shared fixtures. Tests sit next to the code as `*.test.tsx`.
