from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Session
from passlib.context import CryptContext # For hashing passwords
import jwt # For creating tokens
import datetime # For token expiration time
import database # It imports the newly created file.
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os
from dotenv import load_dotenv

load_dotenv()

# --- SECURITY & TOKEN SETUP ---
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Updated: Now we get the SECRET_KEY from the environment
SECRET_KEY = os.getenv("SECRET_KEY") 

if SECRET_KEY is None:
    raise ValueError("SECRET_KEY is not set in environment!")

ALGORITHM = "HS256"

security = HTTPBearer()

app = FastAPI()

# --- SECURITY & TOKEN SETUP ---
# We tell passlib to use the "bcrypt" algorithm to hash passwords
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = "my_super_secret_key" # The key used to sign the token (keep it secret!)
ALGORITHM = "HS256"


# --- 1. DATABASE TABLE TEMPLATES (SQLAlchemy ORM) ---

class UserDB(database.Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True) # unique=True prevents duplicate usernames
    hashed_password = Column(String) # We NEVER save the plain text password

class SkorDB(database.Base):
    __tablename__ = "scores"
    
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String, index=True)
    time_seconds = Column(Integer)
    difficulty_level = Column(String)

database.Base.metadata.create_all(bind=database.engine)


# --- 2. SECURITY/ CONTROL TEMPLATES (Pydantic) ---

class SudokuScore(BaseModel):
    time_seconds: int
    difficulty_level: str

# New template for User Registration & Login
class UserAuth(BaseModel):
    username: str
    password: str


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- TOKEN VERIFICATION  ---
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials 
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub") 
        
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token formatting")
        return username 
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired. Please login again.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token. Access denied.")

# --- 3. ENDPOINTS ---

@app.get("/")
def home_page():
    return {"message": "Hello! My first API is working successfully."}

# --- NEW: REGISTER ENDPOINT ---
@app.post("/register")
def register_user(user: UserAuth, db: Session = Depends(get_db)):
    # 1. Check if user already exists
    existing_user = db.query(UserDB).filter(UserDB.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # 2. Hash the password
    hashed_pw = pwd_context.hash(user.password)
    
    # 3. Save to database
    new_user = UserDB(username=user.username, hashed_password=hashed_pw)
    db.add(new_user)
    db.commit()
    
    return {"message": "User created successfully!"}


# --- NEW: LOGIN ENDPOINT ---
@app.post("/login")
def login_user(user: UserAuth, db: Session = Depends(get_db)):
    # 1. Find the user in the database
    db_user = db.query(UserDB).filter(UserDB.username == user.username).first()
    
    # 2. Check if user exists AND if the password matches the hash
    if not db_user or not pwd_context.verify(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    # 3. Create the JWT Token (VIP Bracelet)
    # Token will expire in 1 hour
    expiration = datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    payload = {"sub": db_user.username, "exp": expiration}
    
    # Encode the payload with our SECRET_KEY
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    
    return {
        "access_token": token, 
        "token_type": "bearer",
        "message": "Login successful!"
    }


# Existing score endpoints
@app.post("/add-score")
def add_score(score: SudokuScore, db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    new_score = SkorDB(
        user_name=current_user,
        time_seconds=score.time_seconds,
        difficulty_level=score.difficulty_level
    )
    db.add(new_score)
    db.commit()
    db.refresh(new_score)
    return {"message": f"Success! Score saved for {current_user}.", "saved_data": new_score}

@app.get("/scores")
def get_scores(db: Session = Depends(get_db)):
    all_scores = db.query(SkorDB).all()
    return all_scores



###########################################################################################################
# Create (Oluşturma) ➔ POST metodu ile yapılır. Yeni bir veri eklemek için kullanılır. (GÖNDERME)

# Read (Okuma) ➔ GET metodu ile yapılır. Var olan verileri veya tek bir veriyi GETİRMEK için kullanılır.

# Update (Güncelleme) ➔ PUT (tamamen değiştirme) veya PATCH (kısmi güncelleme) metodu ile yapılır.

# Delete (Silme) ➔ DELETE metodu ile yapılır. Veriyi silmek için kullanılır.
###########################################################################################################