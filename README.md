# Simple DAG Airflow

A simple Apache Airflow project demonstrating DAG (Directed Acyclic Graph) orchestration with Docker Compose, featuring healthcare ETL workflows and task scheduling.

## Overview

This project provides a containerized Apache Airflow setup with:
- **CeleryExecutor** for distributed task execution
- **PostgreSQL** as the metadata database
- **Redis** as the message broker
- Multiple sample DAGs including healthcare ETL workflows

## Project Structure

```
.
├── dags/                          # DAG definitions
│   ├── test_dag.py               # Simple test DAG with hello task
│   └── healthcare_env_etl.py      # Healthcare ETL DAG with extraction, transformation, and loading
├── config/                         # Airflow configuration
│   └── airflow.cfg               # Airflow configuration file
├── logs/                          # DAG and task logs
├── plugins/                       # Custom Airflow plugins
├── docker-compose.yaml            # Docker Compose configuration
├── .env                          # Environment variables
├── .gitignore                    # Git ignore file
└── README.md                     # This file
```

## Prerequisites

- Docker Engine (version 20.10+)
- Docker Compose (version 2.0+)
- 4GB+ RAM available for Docker
- 2+ CPU cores

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/sondethbpn/Simple_Dag_Airflow.git
cd Simple_Dag_Airflow
```

### 2. Set Environment Variables

Create or update the `.env` file with your configuration:

```bash
AIRFLOW_UID=50000
AIRFLOW_IMAGE_NAME=apache/airflow:3.0.2
_AIRFLOW_WWW_USER_USERNAME=airflow
_AIRFLOW_WWW_USER_PASSWORD=airflow
```

### 3. Initialize Airflow Database

```bash
docker-compose up airflow-init
```

This command initializes the PostgreSQL database and creates the Airflow admin user.

### 4. Start All Services

```bash
docker-compose up -d
```

### 5. Access Airflow UI

Open your browser and navigate to:
- **Airflow UI**: http://localhost:8080
- **Flower (Celery Monitoring)**: http://localhost:5555

Login with:
- **Username**: airflow
- **Password**: airflow (or as configured in `.env`)

## Services

### Core Services

| Service | Purpose | Port |
|---------|---------|------|
| airflow-apiserver | REST API server | 8080 |
| airflow-scheduler | DAG scheduler | N/A |
| airflow-worker | Task execution (Celery) | N/A |
| airflow-triggerer | Event triggering | N/A |
| airflow-dag-processor | DAG parsing | N/A |

### Infrastructure

| Service | Purpose |
|---------|---------|
| postgres | Metadata and result backend database |
| redis | Message broker for Celery |
| flower | Celery monitoring dashboard (optional) |

## DAGs

### test_dag
A simple test DAG that demonstrates basic Airflow functionality:
- **Schedule**: Daily
- **Tasks**: Single task that prints "Hello Airflow!"

### healthcare_env_etl
A healthcare ETL (Extract, Transform, Load) workflow demonstrating real-world use cases:
- **Schedule**: Daily
- **Tasks**:
  1. `extracting_data` - Extract patient data from CSV
  2. `transforming_data` - Clean and transform data
  3. `loading_database` - Load processed data to database
  4. `notifying_doctor` - Send email notification
  5. `generating_diagnosis_report` - Generate diagnostic report

## Common Commands

### View Logs

```bash
# Scheduler logs
docker-compose logs airflow-scheduler

# Worker logs
docker-compose logs airflow-worker

# Follow logs in real-time
docker-compose logs -f airflow-scheduler
```

### Stop Services

```bash
docker-compose down
```

### Stop and Remove All Data

```bash
docker-compose down -v
```

### Enable Flower Dashboard

```bash
docker-compose --profile flower up -d
```

Access Flower at: http://localhost:5555

### Run Specific DAG

```bash
docker-compose exec airflow-scheduler airflow dags trigger healthcare_env_etl
```

## Configuration

### Airflow Config

Edit `config/airflow.cfg` to customize Airflow settings:
- Executor type
- Logging configuration
- Database connection
- Security settings

### Environment Variables

Key environment variables in `docker-compose.yaml`:
- `AIRFLOW__CORE__EXECUTOR`: Task executor type (CeleryExecutor)
- `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN`: Database connection string
- `AIRFLOW__CELERY__BROKER_URL`: Celery broker URL (Redis)

## Troubleshooting

### Services Won't Start

1. Check Docker is running
2. Verify sufficient system resources (4GB RAM, 2+ CPU)
3. Run `docker-compose down -v` to reset and rebuild

### DAGs Not Appearing

1. Ensure DAGs are in the `/dags` directory
2. Check DAG syntax with:
   ```bash
   docker-compose exec airflow-scheduler airflow dags list
   ```
3. Check logs for parsing errors

### Database Connection Issues

1. Verify PostgreSQL is healthy:
   ```bash
   docker-compose exec postgres pg_isready -U airflow
   ```
2. Check Redis connectivity:
   ```bash
   docker-compose exec redis redis-cli ping
   ```

## Uploading to GitHub

### 1. Create a New Repository on GitHub

1. Go to https://github.com/new
2. Create a new repository (don't initialize with README as we have one)
3. Note the repository URL

### 2. Update Your Local Repository

```bash
# Navigate to the project directory
cd /path/to/Simple_Dag_Airflow

# Check git status
git status

# Add all files (excluding what's in .gitignore)
git add .

# Commit changes
git commit -m "Initial commit: Simple DAG Airflow project"

# Add remote repository
git remote set-url origin https://github.com/YOUR_USERNAME/Simple_Dag_Airflow.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 3. Verify Upload

Visit your repository on GitHub to confirm all files are uploaded.

## Contributing

Contributions are welcome. Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit changes (`git commit -m 'Add feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

## License

This project is licensed under the Apache License 2.0 - see the LICENSE file for details.

## References

- [Apache Airflow Documentation](https://airflow.apache.org/)
- [Airflow on Docker](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html)
- [Celery Executor Documentation](https://airflow.apache.org/docs/apache-airflow/stable/executor/celery.html)
- [Docker Compose Documentation](https://docs.docker.com/compose/)

## Support

For issues or questions:
1. Check Airflow logs: `docker-compose logs`
2. Review [Airflow FAQ](https://airflow.apache.org/docs/apache-airflow/stable/faq.html)
3. Open an issue on GitHub
