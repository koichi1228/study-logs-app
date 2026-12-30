```mermaid
flowchart LR
    subgraph Clients ["Clients"]
        Browser[Trainee Browser]
        GAS[Google Sheets / GAS]
        PBI[Power BI]
    end

    subgraph Docker ["🐳 Docker Compose (Month 2)"]
        Nginx["Container 1: nginx<br/>Port 80 (Public Door)<br/>Web Server + Reverse Proxy"]
        API["Container 2: api<br/>main.py + Uvicorn<br/>Port 8000 (Internal)"]
        DB[("Container 3: db<br/>PostgreSQL + schema.sql<br/>Port 5432 (Internal)")]

        Nginx <-->|Forwards /api/*| API
        API <-->|psycopg + .env| DB
    end

    Browser <-->|HTTPS| Nginx
    GAS <-->|HTTPS JSON| Nginx
    PBI <-->|HTTPS JSON| Nginx