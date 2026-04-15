#!/usr/bin/env python3

from app import create_app, db
from app.models import Exercise, Workout, WorkoutExercise
from datetime import date, timedelta

def seed_database():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()
        
        print("🌱 Seeding database...")
        
        exercises = [
            Exercise(name="Bench Press", category="strength", equipment_needed=True),
            Exercise(name="Squat", category="strength", equipment_needed=True),
            Exercise(name="Deadlift", category="strength", equipment_needed=True),
            Exercise(name="Pull Up", category="strength", equipment_needed=True),
            Exercise(name="Running", category="cardio", equipment_needed=False),
            Exercise(name="Cycling", category="cardio", equipment_needed=True),
            Exercise(name="Yoga Flow", category="flexibility", equipment_needed=False),
            Exercise(name="Plank", category="strength", equipment_needed=False),
            Exercise(name="Lunges", category="strength", equipment_needed=False),
            Exercise(name="Jump Rope", category="cardio", equipment_needed=True),
        ]
        
        for exercise in exercises:
            exercise.validate()
            db.session.add(exercise)
        
        db.session.commit()
        print(f"✅ Created {len(exercises)} exercises")
        
        workouts = [
            Workout(date=date.today() - timedelta(days=2), duration_minutes=45, notes="Upper body focus - great session!"),
            Workout(date=date.today() - timedelta(days=5), duration_minutes=60, notes="Leg day! Felt strong."),
            Workout(date=date.today() - timedelta(days=10), duration_minutes=30, notes="Quick cardio session"),
            Workout(date=date.today() - timedelta(days=15), duration_minutes=75, notes="Full body workout"),
        ]
        
        for workout in workouts:
            workout.validate()
            db.session.add(workout)
        
        db.session.commit()
        print(f"✅ Created {len(workouts)} workouts")
        
        workout_exercises = [
            WorkoutExercise(workout_id=1, exercise_id=1, reps=10, sets=3),
            WorkoutExercise(workout_id=1, exercise_id=4, reps=8, sets=3),
            WorkoutExercise(workout_id=1, exercise_id=8, duration_seconds=60),
            WorkoutExercise(workout_id=2, exercise_id=2, reps=12, sets=4),
            WorkoutExercise(workout_id=2, exercise_id=3, reps=8, sets=3),
            WorkoutExercise(workout_id=2, exercise_id=9, reps=15, sets=3),
            WorkoutExercise(workout_id=3, exercise_id=5, duration_seconds=1800),
            WorkoutExercise(workout_id=3, exercise_id=10, duration_seconds=600),
            WorkoutExercise(workout_id=4, exercise_id=1, reps=10, sets=3),
            WorkoutExercise(workout_id=4, exercise_id=2, reps=12, sets=3),
            WorkoutExercise(workout_id=4, exercise_id=5, duration_seconds=1200),
            WorkoutExercise(workout_id=4, exercise_id=7, duration_seconds=300),
        ]
        
        for we in workout_exercises:
            we.validate()
            db.session.add(we)
        
        db.session.commit()
        print(f"✅ Created {len(workout_exercises)} workout-exercise associations")
        
        print("\n🎉 Database seeding complete!")
        print(f"\n📊 Summary:")
        print(f"   - Exercises: {Exercise.query.count()}")
        print(f"   - Workouts: {Workout.query.count()}")
        print(f"   - Workout Exercises: {WorkoutExercise.query.count()}")

if __name__ == "__main__":
    seed_database()