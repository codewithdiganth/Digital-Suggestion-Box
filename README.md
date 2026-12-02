# Digital Suggestion Box

A modern Flask civic engagement platform for submitting, reviewing and tracking local-government suggestions.

## Features

- Public suggestion submission and private eight-digit tracking
- Citizen AI chatbot with session history
- AI-assisted title, category and description drafting
- AI priority recommendations
- AI-assisted explanation of status and officer remarks
- Staff suggestion search, filters and status updates
- Administrator account creation, contact management and activity tracking
- Administrator-issued temporary passwords with forced password changes
- Ward, category, status and AI-priority dashboards
- CSRF protection, password hashing and role-based access
- Status history for citizen tracking
- Session chat history and new-conversation reset
- AI draft preview that requires explicit citizen approval
- Staff-only AI summaries, duplicate review and weekly reports
- Login throttling and 5 MB upload limits
- English and Kannada AI language support
- Contact Support tickets with administrator response and resolution

## System architecture

```text
Browser
  -> Flask routes and templates
  -> Flask-Login / Flask-WTF / SQLAlchemy
  -> SQLite database
  -> Gemini API through secure server-side ai_service.py
```

Staff and citizen roles are enforced in Flask routes. Gemini API keys are read from `.env` and are never sent to browser JavaScript. AI responses are advisory and cannot update database records or citizen statuses automatically.

## Database design

- `User`: citizen, staff and administrator accounts, unique username and mobile number, password hash, role and login lock fields. Legacy email and setup-token columns are retained but are no longer used.
- `Suggestion`: citizen details, tracking ID, category, status, ward, photo and AI priority.
- `ActivityLog`: administrative actions and status-change audit records.
- `StatusHistory`: ordered status and remark history for each suggestion.
- `SupportTicket`: citizen support requests, ticket ID, category, status, response and resolution time.

The relationship is:

```text
User 1 ---- many ActivityLog
User 1 ---- many StatusHistory (optional changed_by)
Suggestion 1 ---- many StatusHistory
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app run.py db upgrade
python run.py
```

Open `http://127.0.0.1:5000`.

## Environment configuration

Copy the sample file:

```bash
cp .env.example .env
```

Configure:

- `SECRET_KEY`: a long random value
- `DATABASE_URL`: normally `sqlite:///suggestions.db`
- `APP_ENV`: `development` or `production`
- `SESSION_COOKIE_SECURE`: `true` behind HTTPS
- `GEMINI_API_KEY`: Google Gemini API key for full AI chat and writing assistance
- `GEMINI_MODEL`: normally `gemini-3.5-flash-lite`
Never commit `.env` or expose API keys in browser JavaScript.

Without `GEMINI_API_KEY`, the chat provides limited offline guidance and
database-backed status lookups, but it cannot answer general questions with AI.
The interface will say when AI configuration is incomplete. Add the key to
`.env` and restart Flask; never put the key in browser code. Suggestion writing
offers improvement, grammar correction, professional wording, summarizing,
category suggestions and title suggestions. Citizens review and apply drafts
themselves; AI never submits a suggestion.
Current government schemes and policies are not verified by the assistant, so
citizens are directed to official local-government sources rather than given
guessed information.

## Database migrations

```bash
flask --app run.py db upgrade
flask --app run.py db current
flask --app run.py db heads
```

The migration head is `f4a1b2c3d4e5`.

## Tests

```bash
source .venv/bin/activate
python -m unittest discover -s tests -v
```

The current suite contains 37 tests covering public submission and tracking,
authentication and role restrictions, account management, AI provider
fallbacks, English/Kannada handling, conversation memory, drafting, dashboard
features, support tickets, and status activity.

## Roles

- Citizens/public users can submit and track suggestions. Registered citizens can also sign in with their generated User ID.
- Staff and administrators can sign in with their username or mobile number.
- Staff can view and update suggestions and view staff activity.
- Administrators can perform staff functions, create and search citizen/staff accounts, edit account details, activate/deactivate accounts, and reset passwords without email.
- Staff and administrators cannot submit citizen suggestions.

Account creation and password resets generate a cryptographically secure temporary password. It is shown once in a no-cache administrator response, stored only as a password hash, and must be changed at the account's next login. Users can sign in with their username, legacy User ID, or mobile number. No SMTP or email credentials are required. Existing email values are retained in the database but are not used for authentication or password resets.

## JSON API

- `POST /api/suggestions` — public suggestion submission
- `GET /api/suggestions/<tracking_id>` — public tracking
- `GET /api/suggestions` — staff/admin suggestion list
- `PATCH /api/suggestions/<id>` — staff/admin status update
- `POST /api/ai/chat` — citizen chatbot
- `POST /api/ai/suggestion-draft` — citizen draft assistance
- `POST /api/ai/tracking/<tracking_id>` — citizen tracking explanation
- `POST /api/ai/chat/reset` — start a new citizen chat conversation
- `GET /support` — public support request form
- `POST /support` — create a support ticket
- `GET /admin/support` — administrator support-ticket search and management

Example public submission:

```bash
curl -X POST http://localhost:5000/api/suggestions \
  -H 'Content-Type: application/json' \
  -d '{"name":"Alex","title":"Repair damaged crossing","category":"Roads and Infrastructure","ward":"Ward 2","description":"Repair the damaged pedestrian crossing."}'
```
