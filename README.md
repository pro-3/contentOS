# ContentOS

> The AI Operating System for Content Creators

## Quick Start

```bash
# 1. Clone and setup
git clone https://github.com/YOUR_USERNAME/contentos
cd contentos

# 2. Environment
cp .env.example .env
# Fill in your keys in .env

# 3. Start everything
docker compose up

# 4. Run migrations (first time only)
docker compose exec api alembic upgrade head

# 5. Check it works
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "ok",
  "app": "ContentOS API",
  "version": "0.1.0",
  "environment": "development"
}
```

API docs: http://localhost:8000/docs

---

## Project Structure

```
contentos/
  apps/
    api/          ← FastAPI backend
    web/          ← Next.js frontend (Week 2)
  workers/        ← TaskIQ background workers (Week 3)
  docs/           ← Architecture docs
  docker-compose.yml
```

## Migration Plan

| Migration | Tables | When |
|-----------|--------|------|
| 001 | users, workspaces, workspace_members, channels, projects, agent_runs, prompt_versions, agent_memories | Week 1 ✅ |
| 002 | research_reports, scripts, scenes, assets, videos, publications | Week 2 |
| 003 | analytics, knowledge_entries | Month 2 |
| 004 | workflows, workflow_runs, tasks, events, activity_logs | Month 3 |
| 005 | channel_members, invitations, integrations | Month 4+ |

## Tech Stack

- **Backend**: FastAPI + Python 3.13 + SQLAlchemy 2 (async)
- **Database**: PostgreSQL 16
- **Cache/Queue**: Redis 7 + TaskIQ
- **AI**: Gemini (default) → OpenAI → Ollama via AI Gateway
- **Frontend**: Next.js 15 + TypeScript + Tailwind + shadcn/ui
- **Video**: FFmpeg + Pexels/Pixabay
- **Voice**: ElevenLabs
- **Storage**: Cloudinary
- **Auth**: Supabase
