class User:
    def __init__(self, id, username, firstname, lastname, email, rol):
        self.__id = id
        self.__username = username
        self.__firstname = firstname
        self.__lastname = lastname
        self.__email = email
        self.__rol = rol

    @property
    def id(self):
        return self.__id
    
    @property
    def username(self):
        return self.__username
    
    @username.setter
    def username(self, newUsername):
        if not newUsername:
            raise ValueError("El username no puede estar vacio.")
        self.__username = newUsername
    
    @property
    def firstname(self):
        return self.__firstname
    
    @firstname.setter
    def firstname(self, newFirstname):
        if not newFirstname:
            raise ValueError("El fistname no puede estar vacio.")
        self.__firstname = newFirstname
    
    @property
    def lastname(self):
        return self.__lastname
    
    @lastname.setter
    def lastname(self, newLastname):
        if not newLastname:
            raise ValueError("El lastname no puede estar vacio.")
        self.__lastname = newLastname
    
    @property
    def email(self):
        return self.__email
    
    @email.setter
    def email(self, newEmail):
        if not newEmail:
            raise ValueError("El email no puede estar vacio.")
        self.__email = newEmail
    
    @property
    def rol(self):
        return self.__rol

class JWT:
    def __init__(self, **kwargs):
        self.__token = kwargs.get("token")
        self.__refreshToken = kwargs.get("refreshToken")
        self.__type = kwargs.get("type")
        self.__user = User(
            kwargs.get("idUsuario"),
            kwargs.get("username"),
            kwargs.get("nombre"),
            kwargs.get("apellido"),
            kwargs.get("email"),
            kwargs.get("rol")
        )

    @property
    def token(self):
        return self.__token
    
    @property
    def refreshToken(self):
        return self.__refreshToken
    
    @property
    def type(self):
        return self.__type
    
    @property
    def user(self):
        return self.__user
    
class Response:
    def __init__(self, status_code, body=None, message=None):
        self.__status_code = status_code
        self.__message = message

        if status_code == 200:
            self.__jwt = JWT(**body)
            self.__message = message
        else:
            self.__jwt = None

    @property
    def jwt(self):
        return self.__jwt
    
    @property
    def message(self):
        return self.__message
    
    @property
    def status_code(self):
        return self.__status_code