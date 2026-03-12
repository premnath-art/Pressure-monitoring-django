# Pressure Monitoring System (Django)

## Project Overview
This project is a Django-based pressure monitoring system used to monitor patient seat pressure to help prevent pressure ulcers.

## Features
- Patient pressure monitoring
- Patient comments and clinician replies
- Pressure trend graph visualization
- Heatmap visualization for pressure distribution
- Pressure alert system

## Technologies Used
- Python
- Django
- HTML
- Chart.js (for graphs)

## System Architecture
This project follows the Django MVT (Model-View-Template) architecture.

Model:
- Comment model (stores patient name, pressure value, comments and clinician reply)

View:
- comments_view()
- pressure_trend()
- heatmap_view()
- pressure_alert()

Templates:
- comments.html
- trend.html
- heatmap.html
- alert.html

## How to Run

1. Install dependencies
