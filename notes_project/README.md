Notes Web Application

Description

Simple Notes Web App built with Python Flask and MariaDB, deployed on AWS EC2 Red Hat server.

Technologies

* Python Flask
* MariaDB
* AWS EC2
* EBS Backup Volume

Database

Database name:
notes

Table:
notedb

Run Application

python3 app.py

Application runs on:

http://EC2-Public-IP:5000

Backup

Backup volume mounted at:

/backup

Database backup command:

mysqldump -u root -p notes > /backup/notes_backup.sql

Structure

notes_project/
├── app.py
└── templates/
    └── index.html

Status

Application deployed successfully on AWS EC2 with MariaDB and database backup configuration.
