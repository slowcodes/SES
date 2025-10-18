from datetime import datetime

from sqlalchemy import Integer, Column, String, ForeignKey, Date, DateTime, LargeBinary, Boolean
from sqlalchemy.orm import relationship, declarative_base
from enum import Enum

Base = declarative_base()
from models.mixins import SoftDeleteMixin
from models.student import Semester, AcademicLevel


class GovernmentType(str, Enum):
    Federal = 'Federal'
    State = 'State'
    Private = 'Private'
    Mission = 'Mission'


class Institution(Base, SoftDeleteMixin):
    __tablename__ = "institutions"

    id = Column(Integer, primary_key=True, index=True)
    institution_name = Column(String(100), unique=True, index=True, nullable=False)
    institution_code = Column(String(10), unique=True, index=True, nullable=False)
    institution_address = Column(String(200), nullable=False)
    institution_logo = Column(LargeBinary)
    government_type = Column(GovernmentType, default=GovernmentType.Private)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    lga_id = Column(Integer, ForeignKey("lga.id", ondelete="SET NULL"), nullable=True)
    longitude = Column(String(20))
    latitude = Column(String(20))
    website = Column(String(100))

    lga = relationship("Lga", back_populates="institutions")
    schools = relationship("School", back_populates="institution")


class School(Base, SoftDeleteMixin):
    __tablename__ = "schools"

    id = Column(Integer, primary_key=True, index=True)
    school_name = Column(String(100), unique=True, index=True, nullable=False)
    institution_id = Column(Integer, ForeignKey("institutions.id", ondelete="SET NULL"), nullable=True)

    institution = relationship("Institution", back_populates="schools")


class Course(Base, SoftDeleteMixin):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    course_name = Column(String(100), unique=True, index=True, nullable=False)
    course_code = Column(String(10), unique=True, index=True, nullable=False)
    school_id = Column(Integer, ForeignKey("schools.id", ondelete="SET NULL"), nullable=True)

    school = relationship("School", back_populates="courses")


class ModuleType(str, Enum):
    Elective = 'Elective'
    Compulsory = 'Compulsory'


class Module(Base, SoftDeleteMixin):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, index=True)
    module_name = Column(String(100), unique=True, index=True, nullable=False)
    module_code = Column(String(10), unique=True, index=True, nullable=False)
    module_type = Column(ModuleType, default=ModuleType.Compulsory)
    credit_units = Column(Integer, nullable=False)


class SemesterCreditLimit(Base, SoftDeleteMixin):
    __tablename__ = "semester_credit_limits"

    id = Column(Integer, primary_key=True, index=True)
    min_credits = Column(Integer, nullable=False)
    max_credits = Column(Integer, nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)
    semester = Column(Semester, nullable=False)
    academic_level = Column(AcademicLevel, nullable=False)

    level = relationship("AcademicLevel", back_populates="semester_credit_limits")
