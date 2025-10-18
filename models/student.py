from datetime import datetime

from sqlalchemy import Integer, Column, String, ForeignKey, Date, DateTime, LargeBinary, Boolean
from sqlalchemy.orm import relationship, declarative_base
from enum import Enum

from models.mixins import SoftDeleteMixin
Base = declarative_base()


class MaritalStatus(str, Enum):
    Single = 'Single'
    Married = 'Married'
    Divorced = 'Divorced'
    Separated = 'Separated'
    Confidential = 'Prefer not to say'


class Religion(str, Enum):
    Christianity = 'Christianity'
    Islam = 'Islam'
    ATR = 'African Traditial Religion'
    Others = 'Other Religion'


class Sex(str, Enum):
    Male = 'Male'
    Female = 'Female'


class State(Base):
    __tablename__ = "state"

    id = Column(Integer, primary_key=True, index=True)
    state = Column(String(30), unique=True, index=True, nullable=False)

    lga = relationship("Lga", back_populates="state")


class Lga(Base):
    __tablename__ = "lga"

    id = Column(Integer, primary_key=True, index=True)
    lga = Column(String(25), nullable=False)
    state_id = Column(Integer, ForeignKey("state.id", ondelete="cascade"))

    state = relationship("State", back_populates="lga")
    student = relationship("Student", back_populates="lga")


class Student(Base, SoftDeleteMixin):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    evn = Column(String(11), unique=True, index=True, nullable=False)
    marital_status = Column(MaritalStatus, default=MaritalStatus.Confidential)
    religion = Column(Religion, default=MaritalStatus.Confidential)
    dob = Column(Date, nullable=False)
    home_town = Column(String(15), unique=True, index=True, nullable=False)
    sex = Column(Sex, default=Sex.Female)
    matric_number = Column(String(20), unique=True, index=True, nullable=False)
    lga_id = Column(Integer, ForeignKey("lga.id", ondelete="cascade"))
    user_id = Column(Integer, ForeignKey("users.id", ondelete="cascade"))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    photo = Column(LargeBinary, nullable=True)

    lga = relationship("Lga", back_populates="student")
    user = relationship("User", back_populates="student")


class jamb_number(Base, SoftDeleteMixin):
    __tablename__ = "jamb_number"

    id = Column(Integer, primary_key=True, index=True)
    jamb_number = Column(String(15), unique=True, index=True, nullable=False)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="cascade"))

    student = relationship("Student", back_populates="jamb_number")


class Relationship(str, Enum):
    Parent = 'Parent'
    Brother = 'Brother'
    Sister = 'Sister'
    Cousin = 'Cousin'
    Nephew = 'Nephew'
    Niece = 'Niece'
    Uncle = 'Uncle'
    Aunt = 'Aunt'


class Finger(str, Enum):
    LEFT_PINKY = "Left Pinky"
    LEFT_INDEX = "Left Index"
    RIGHT_PINKY = "Right Pinky"
    LEFT_THUMB = "Left Thumb"
    RIGHT_THUMB = "Right Thumb"
    RIGHT_INDEX = "Right Index"


class NextOfKin(Base, SoftDeleteMixin):
    __tablename__ = "next_of_kin"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    other_name = Column(String(50))
    relationship = Column(Relationship, nullable=False)
    phone = Column(String(15), nullable=False)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="cascade"))

    student = relationship("Student", back_populates="next_of_kin")


class Addresses(Base, SoftDeleteMixin):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    address_line1 = Column(String(100), nullable=False)
    address_line2 = Column(String(100))
    lga_id = Column(Integer, ForeignKey("lga.id", ondelete="cascade"))


class AcademicSession(Base, SoftDeleteMixin):
    __tablename__ = "academic_sessions"

    id = Column(Integer, primary_key=True, index=True)
    session = Column(String(9), unique=True, index=True, nullable=False)  # e.g 2022/2023
    is_current = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class StudentTermlyAddress(Base, SoftDeleteMixin):
    __tablename__ = "student_termly_address"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="cascade"))
    address_id = Column(Integer, ForeignKey("addresses.id", ondelete="cascade"))
    term = Column(String(10), nullable=False)
    session_id = Column(Integer, ForeignKey("academic_sessions.id", ondelete="cascade"))
    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="termly_addresses")
    address = relationship("Addresses")
    session = relationship("AcademicSession")


class NextOfKinAddress(Base, SoftDeleteMixin):
    __tablename__ = "next_of_kin_address"

    id = Column(Integer, primary_key=True, index=True)
    next_of_kin_id = Column(Integer, ForeignKey("next_of_kin.id", ondelete="cascade"))
    address_id = Column(Integer, ForeignKey("addresses.id", ondelete="cascade"))
    created_at = Column(DateTime, default=datetime.utcnow)

    next_of_kin = relationship("NextOfKin", back_populates="addresses")
    address = relationship("Addresses")


class StudentFingerprint(Base, SoftDeleteMixin):
    __tablename__ = "student_fingerprints"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="cascade"))
    finger = Column(Finger, nullable=False)
    fingerprint_data = Column(LargeBinary, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="fingerprints")


class AcademicLevel(str, Enum):
    NCE_1 = 'NCE I'
    NCE_2 = 'NCE II'
    NCE_3 = 'NCE II'
    OND_1 = 'OND I'
    OND_2 = 'OND II'
    HND_1 = 'HND I'
    HND_2 = 'HND II'


class ProgrammeType(str, Enum):
    FullTime = 'Full-Time'
    PartTime = 'Part-Time'
    Sandwich = 'Sandwich'


class Semester(str, Enum):
    First_Semester = 'First Semester'
    Second_Semester = 'Second Semester'
    Third_Semester = 'Third Semester'


class Enrollment(Base, SoftDeleteMixin):
    __tablename__ = "student_fingerprints"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="cascade"))
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="cascade"))
    session_id = Column(Integer, ForeignKey("academic_sessions.id", ondelete="cascade"))
    academic_level = Column(AcademicLevel, nullable=False)
    programme_type = Column(ProgrammeType, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
    session = relationship("AcademicSession")
