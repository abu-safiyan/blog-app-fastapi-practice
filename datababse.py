from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from bcrypt import hashpw, gensalt
import os
from dotenv import load_dotenv


load_dotenv(dotenv_path='.env')

DATABASE_URL = f'mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:3306/{os.getenv('DB_NAME')}'

engine = create_engine(DATABASE_URL)
localSession = sessionmaker(engine)
Base = declarative_base()


dummy_user = {
    'admin': {
        'username' : 'admin',
        'hashed_password' : hashpw('1234'.encode(), gensalt()).decode()
    }
}
