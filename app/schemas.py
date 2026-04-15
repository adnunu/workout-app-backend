from marshmallow import Schema, fields, validate, ValidationError, post_load
from app.models import Exercise, Workout, WorkoutExercise
from datetime import datetime

def validate_future_date(date):
    if date and date > datetime.now().date():
        raise ValidationError("Workout date cannot be in the future")

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=[
        validate.Length(min=2, max=100, error="Exercise name must be between 2 and 100 characters"),
        validate.Regexp(r'^[a-zA-Z0-9\s\-_]+$', error="Exercise name can only contain letters, numbers, spaces, hyphens, and underscores")
    ])
    category = fields.Str(required=True, validate=validate.OneOf(
        ['strength', 'cardio', 'flexibility', 'balance'],
        error="Category must be one of: strength, cardio, flexibility, balance"
    ))
    equipment_needed = fields.Bool(missing=False)
    
    @post_load
    def make_exercise(self, data, **kwargs):
        return Exercise(**data)


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True, validate=validate_future_date)
    duration_minutes = fields.Int(required=True, validate=[
        validate.Range(min=1, max=720, error="Duration must be between 1 and 720 minutes")
    ])
    notes = fields.Str(validate=validate.Length(max=1000))
    
    @post_load
    def make_workout(self, data, **kwargs):
        return Workout(**data)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    reps = fields.Int(validate=validate.Range(min=1, error="Reps must be positive"))
    sets = fields.Int(validate=validate.Range(min=1, error="Sets must be positive"))
    duration_seconds = fields.Int(validate=validate.Range(min=1, error="Duration must be positive"))
    
    @post_load
    def make_workout_exercise(self, data, **kwargs):
        if not any([data.get('reps'), data.get('sets'), data.get('duration_seconds')]):
            raise ValidationError("Must specify at least one of: reps, sets, or duration_seconds")
        return WorkoutExercise(**data)


class WorkoutExerciseDetailSchema(WorkoutExerciseSchema):
    exercise = fields.Nested(ExerciseSchema, dump_only=True)


class WorkoutDetailSchema(WorkoutSchema):
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseDetailSchema), dump_only=True)


class ExerciseDetailSchema(ExerciseSchema):
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)