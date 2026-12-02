# CareerConnect

AI-powered Recruitment and Internship Management Platform.

## Technologies

- Odoo 19 Community
- PostgreSQL 16
- n8n
- Docker and Docker Compose
- Python and XML

## Requirements

- Docker Desktop
- Git
- VS Code

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/kghoffrane-debug/CareerConnect.git
   cd CareerConnect
   ```
2. Create your environment files:
   ```
   cp .env.example .env
   cp config/odoo.conf.example config/odoo.conf
   ```
3. Edit `.env` and `config/odoo.conf` and replace every `CHANGE_ME` with your own secret values.
4. Start the services:
   ```
   docker compose up -d
   ```
5. Check that the 3 containers are running:
   ```
   docker compose ps
   ```

## Access

- Odoo: http://localhost:8069
- n8n: http://localhost:5678

## Useful commands

- Stop: `docker compose down`
- Restart Odoo: `docker compose restart odoo`
- Logs: `docker compose logs odoo`
- Never run `docker compose down -v` (it deletes the databases)

## Custom modules

Put Odoo modules in `custom_addons/`. In Odoo, activate developer mode,
click **Update Apps List**, then install the module.
