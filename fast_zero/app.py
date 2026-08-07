from fastapi import APIRouter, FastAPI, status
from fast_zero.schemas import UserSchema, UserPublic, UserDB, UserList

app = FastAPI()
router = APIRouter()

database = []


@app.get('/')
def read_root():
    return {'message': 'Olá python'}


@app.post(
    '/users/', status_code=status.HTTP_201_CREATED, response_model=UserPublic
)
def create_user(user: UserSchema):
    user_with_id = UserDB(**user.model_dump(), id=len(database) + 1)

    database.append(user_with_id)

    return user_with_id


@app.get('/users/', response_model=UserList)
def read_users():
    return {'users': database}


app.include_router(router)
