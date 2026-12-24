# Skillpath frontend

A responsive React demo for the Smart Learning Management & Skill Recommendation Platform. It runs independently with browser-persisted mock data; it does not implement backend logic or database operations.

## Requirements

- Node.js 20 or newer
- npm

## Install and run

```bash
cd frontend
npm install
npm run dev
```

Open the local URL printed by Vite. Create a demo account from **Create an account**, or sign in with any valid email and a password of at least six characters. Demo profile, course and progress updates are saved to this browser's local storage.

To create and serve a production build:

```bash
npm run build
npm run preview
```

## Frontend structure

- `src/pages/` — login, registration, dashboard, profile, skill gap, recommendations, progress and report screens.
- `src/components/` — shared navigation, cards, progress bars, page headers and course cards.
- `src/data/mockData.js` — clearly separated demonstration roles, skills, courses and activity.
- `src/context/LearningContext.jsx` — client-side demo state and local storage persistence.
- `src/services/api.js` — Axios client and module service wrappers prepared for API contract paths.

Set `VITE_API_BASE_URL` in a `frontend/.env` file when the backend base URL is provided. Service calls accept endpoint paths as arguments because the team has not yet supplied API contracts; no endpoint paths are assumed. Replace the mock-data consumers with the agreed API responses during integration.

The login and registration screens are demo-only and do not provide real authentication or authorization.
