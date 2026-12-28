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