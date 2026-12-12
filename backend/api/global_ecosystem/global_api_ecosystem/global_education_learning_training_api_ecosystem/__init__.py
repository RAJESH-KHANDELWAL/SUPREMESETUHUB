"""GLOBAL EDUCATION LEARNING TRAINING API public interface."""
from .routes import router
from .service import EducationLearningTrainingAPIService
__all__=["router","EducationLearningTrainingAPIService"]
