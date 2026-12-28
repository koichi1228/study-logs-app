study_logs/
├── db/                  # SQL schemas, views, and sample seed data
│   └── schema.sql
├── backend/             # FastAPI Python app (Month 1)
├── frontend/            # Simple peer-viewing web UI (Month 2)
├── nginx/               # Reverse proxy & TLS config (Month 2)
├── tests/               # pytest test suite (Month 2)
├── terraform/           # AWS VPC, EC2, and RDS/Postgres IaC (Month 3)
├── docker-compose.yml   # Local container orchestration (Month 2)
├── .gitignore           # Blocks .env, __pycache__, raw CSVs, etc.
└── README.md



```mermaid
flowchart LR
    subgraph Clients ["Clients (Month 2–3)"]
        Browser[Trainee Browser]
        GAS[Google Sheets / GAS]
        PBI[Power BI]
    end

    Nginx["Nginx (Reverse Proxy)<br/>Month 2 · Port 80/443"]

    subgraph Month 1
        FastAPI["FastAPI + Uvicorn<br/>Port 8000"]
        DB[("PostgreSQL<br/>Port 5432<br/>")]
        FastAPI <-->|SQL / psycopg| DB
    end

    Browser <-->|HTTPS| Nginx
    GAS <-->|HTTPS JSON| Nginx
    PBI <-->|HTTPS JSON| Nginx
    Nginx <-->|HTTP| FastAPI