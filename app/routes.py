from flask import Blueprint, request, jsonify
from app import db
from app.models import Exercise, Workout, WorkoutExercise
from app.schemas import ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema, WorkoutDetailSchema, ExerciseDetailSchema

bp = Blueprint('api', __name__, url_prefix='/api')

# Schema instances for reuse
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
workout_detail_schema = WorkoutDetailSchema()
exercise_detail_schema = ExerciseDetailSchema()


# ============ EXERCISE ENDPOINTS ============

@bp.route('/exercises', methods=['GET'])
def get_exercises():
    """Get all exercises"""
    exercises = Exercise.query.all()
    return jsonify(exercises_schema.dump(exercises))


@bp.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    """Get a single exercise by ID"""
    exercise = Exercise.query.get_or_404(id)
    return jsonify(exercise_detail_schema.dump(exercise))


@bp.route('/exercises', methods=['POST'])
def create_exercise():
    """Create a new exercise"""
    try:
        data = request.get_json()
        exercise = exercise_schema.load(data)
        exercise.validate()
        db.session.add(exercise)
        db.session.commit()
        return jsonify(exercise_schema.dump(exercise)), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@bp.route('/exercises/<int:id>', methods=['PUT'])
def update_exercise(id):
    """Update an existing exercise"""
    exercise = Exercise.query.get_or_404(id)
    try:
        data = request.get_json()
        exercise.name = data.get('name', exercise.name)
        exercise.category = data.get('category', exercise.category)
        exercise.equipment_needed = data.get('equipment_needed', exercise.equipment_needed)
        exercise.validate()
        db.session.commit()
        return jsonify(exercise_schema.dump(exercise))
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@bp.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    """Delete an exercise"""
    exercise = Exercise.query.get_or_404(id)
    db.session.delete(exercise)
    db.session.commit()
    return jsonify({'message': 'Exercise deleted successfully'}), 200


# ============ WORKOUT ENDPOINTS ============

@bp.route('/workouts', methods=['GET'])
def get_workouts():
    """Get all workouts"""
    workouts = Workout.query.order_by(Workout.date.desc()).all()
    return jsonify(workouts_schema.dump(workouts))


@bp.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    """Get a single workout with its exercises"""
    workout = Workout.query.get_or_404(id)
    return jsonify(workout_detail_schema.dump(workout))


@bp.route('/workouts', methods=['POST'])
def create_workout():
    """Create a new workout"""
    try:
        data = request.get_json()
        workout = workout_schema.load(data)
        workout.validate()
        db.session.add(workout)
        db.session.commit()
        return jsonify(workout_schema.dump(workout)), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@bp.route('/workouts/<int:id>', methods=['PUT'])
def update_workout(id):
    """Update an existing workout"""
    workout = Workout.query.get_or_404(id)
    try:
        data = request.get_json()
        workout.date = data.get('date', workout.date)
        workout.duration_minutes = data.get('duration_minutes', workout.duration_minutes)
        workout.notes = data.get('notes', workout.notes)
        workout.validate()
        db.session.commit()
        return jsonify(workout_schema.dump(workout))
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@bp.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    """Delete a workout"""
    workout = Workout.query.get_or_404(id)
    db.session.delete(workout)
    db.session.commit()
    return jsonify({'message': 'Workout deleted successfully'}), 200


# ============ WORKOUT EXERCISE ENDPOINTS ============

@bp.route('/workouts/<int:workout_id>/exercises', methods=['GET'])
def get_workout_exercises(workout_id):
    """Get all exercises for a specific workout"""
    workout = Workout.query.get_or_404(workout_id)
    return jsonify(workout_exercises_schema.dump(workout.workout_exercises))


@bp.route('/workouts/<int:workout_id>/exercises', methods=['POST'])
def add_exercise_to_workout(workout_id):
    """Add an exercise to a workout"""
    try:
        data = request.get_json()
        data['workout_id'] = workout_id
        workout_exercise = workout_exercise_schema.load(data)
        workout_exercise.validate()
        db.session.add(workout_exercise)
        db.session.commit()
        return jsonify(workout_exercise_schema.dump(workout_exercise)), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@bp.route('/workout-exercises/<int:id>', methods=['PUT'])
def update_workout_exercise(id):
    """Update a workout-exercise association"""
    workout_exercise = WorkoutExercise.query.get_or_404(id)
    try:
        data = request.get_json()
        workout_exercise.reps = data.get('reps', workout_exercise.reps)
        workout_exercise.sets = data.get('sets', workout_exercise.sets)
        workout_exercise.duration_seconds = data.get('duration_seconds', workout_exercise.duration_seconds)
        workout_exercise.validate()
        db.session.commit()
        return jsonify(workout_exercise_schema.dump(workout_exercise))
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@bp.route('/workout-exercises/<int:id>', methods=['DELETE'])
def remove_exercise_from_workout(id):
    """Remove an exercise from a workout"""
    workout_exercise = WorkoutExercise.query.get_or_404(id)
    db.session.delete(workout_exercise)
    db.session.commit()
    return jsonify({'message': 'Exercise removed from workout successfully'}), 200


# ============ STATISTICS ENDPOINTS ============

@bp.route('/stats/workouts', methods=['GET'])
def get_workout_stats():
    """Get workout statistics"""
    total_workouts = Workout.query.count()
    total_exercises_performed = WorkoutExercise.query.count()
    avg_duration = db.session.query(db.func.avg(Workout.duration_minutes)).scalar() or 0
    
    return jsonify({
        'total_workouts': total_workouts,
        'total_exercises_performed': total_exercises_performed,
        'average_workout_duration_minutes': round(avg_duration, 2)
    })