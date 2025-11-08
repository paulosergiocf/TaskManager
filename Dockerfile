FROM python:3.10-slim as builder

# Definir o diretório de trabalho
WORKDIR /app

# Copiar apenas o arquivo de requisitos para instalar as dependências
COPY ./requirements.txt .

# Instalar as dependências
RUN pip install --no-cache-dir -r requirements.txt --root-user-action=ignore

# Copiar o restante do código da aplicação
COPY . .

# Definir variáveis de ambiente necessárias para a construção
ARG DJANGO_SETTINGS_MODULE
ARG DEBUG
ARG SECRET_KEY
ARG PGUSER
ARG PGPASSWORD
ARG PGDATABASE
ARG PGHOST
ARG PGPORT

# Exportar variáveis de ambiente para o comando collectstatic
ENV DJANGO_SETTINGS_MODULE=${DJANGO_SETTINGS_MODULE}
ENV DEBUG=${DEBUG}
ENV SECRET_KEY=${SECRET_KEY}
ENV PGUSER=${PGUSER}
ENV PGPASSWORD=${PGPASSWORD}
ENV PGDATABASE=${PGDATABASE}
ENV PGHOST=${PGHOST}
ENV PGPORT=${PGPORT}

# Coletar arquivos estáticos
RUN DJANGO_SETTINGS_MODULE=${DJANGO_SETTINGS_MODULE} \
    DEBUG=${DEBUG} \
    SECRET_KEY=${SECRET_KEY} \
    PGUSER=${PGUSER} \
    PGPASSWORD=${PGPASSWORD} \
    PGDATABASE=${PGDATABASE} \
    PGHOST=${PGHOST}\
    PGPORT=${PGPORT}\

    python manage.py collectstatic --clear --no-input

EXPOSE ${APPPORT}

# Definir o comando padrão para iniciar o servidor
CMD ["sh", "-c", "python manage.py runserver 0.0.0.0:${APPPORT}"]