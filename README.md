#  Workout Application Backend API

A robust RESTful API for a workout tracking application built with Flask, SQLAlchemy, and Marshmallow. This backend enables personal trainers to manage workouts and exercises with comprehensive validation and data integrity features.

##  Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Validation Rules](#validation-rules)
- [Database Schema](#database-schema)
- [Testing](#testing)
- [Error Handling](#error-handling)

##  Features

- Complete CRUD operations for exercises, workouts, and workout-exercise associations
- Advanced data validation at model, schema, and database levels
- Complex relationship management with proper constraints
- RESTful API design following best practices
- Comprehensive error handling
- Database seeding for development and testing

##  Tech Stack

- Python 3.8+
- Flask 2.2.2
- Flask-SQLAlchemy 3.0.3 (ORM)
- Flask-Migrate 3.1.0 (Database migrations)
- Marshmallow 3.20.1 (Serialization/Validation)
- SQLite (Development) / PostgreSQL compatible

##  Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd workout-app-backend