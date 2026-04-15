from app import db
from datetime import datetime
from sqlalchemy import CheckConstraint, UniqueConstraint

class Exercise(db.Model):
    __tablename__ = 'exercises'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(db.Boolean, default=False)
    
    workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade='all, delete-orphan')
    
    __table_args__ = (
        CheckConstraint('category IN ("strength", "cardio", "flexibility", "balance")', 
                       name='check_category_valid'),
        CheckConstraint('length(name) >= 2', name='check_name_length'),
    )
    
    def validate(self):
        if not self.name or len(self.name.strip()) < 2:
            raise ValueError("Exercise name must be at least 2 characters")
        valid_categories = ['strength', 'cardio', 'flexibility', 'balance']
        if self.category not in valid_categories:
            raise ValueError(f"Category must be one of: {', '.join(valid_categories)}")
        return True
    
    def __repr__(self):
        return f'<Exercise {self.name}>'


class Workout(db.Model):
    __tablename__ = 'workouts'
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)
    
    workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan')
    
    __table_args__ = (
        CheckConstraint('duration_minutes > 0', name='check_duration_positive'),
        CheckConstraint('duration_minutes <= 720', name='check_duration_max'),
    )
    
    def validate(self):
        if self.duration_minutes <= 0:
            raise ValueError("Duration must be positive")
        if self.duration_minutes > 720:
            raise ValueError("Duration cannot exceed 720 minutes (12 hours)")
        if self.date and self.date > datetime.now().date():
            raise ValueError("Workout date cannot be in the future")
        return True
    
    def __repr__(self):
        return f'<Workout {self.date}>'


class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'
    
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)
    
    workout = db.relationship('Workout', back_populates='workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')
    
    __table_args__ = (
        CheckConstraint('reps IS NOT NULL OR sets IS NOT NULL OR duration_seconds IS NOT NULL',
                       name='check_at_least_one_metric'),
        CheckConstraint('reps IS NULL OR reps > 0', name='check_reps_positive'),
        CheckConstraint('sets IS NULL OR sets > 0', name='check_sets_positive'),
        CheckConstraint('duration_seconds IS NULL OR duration_seconds > 0', 
                       name='check_duration_seconds_positive'),
        UniqueConstraint('workout_id', 'exercise_id', name='unique_workout_exercise'),
    )
    
    def validate(self):
        if not self.workout_id or not self.exercise_id:
            raise ValueError("Workout ID and Exercise ID are required")
        
        has_metric = self.reps or self.sets or self.duration_seconds
        if not has_metric:
            raise ValueError("Must specify at least one of: reps, sets, or duration_seconds")
        
        if self.reps and self.reps <= 0:
            raise ValueError("Reps must be positive")
        if self.sets and self.sets <= 0:
            raise ValueError("Sets must be positive")
        if self.duration_seconds and self.duration_seconds <= 0:
            raise ValueError("Duration seconds must be positive")
        
        return True
    
    def __repr__(self):
        return f'<WorkoutExercise Workout:{self.workout_id} Exercise:{self.exercise_id}>'