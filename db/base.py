from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase
from typing import Annotated


str_256 = Annotated[str, 256]
str_128 = Annotated[str, 128]

class Base (DeclarativeBase):
    type_annotation_map = {
        str_256: String(256)
        , str_128: String(128)
        , # past into this new_types ;3
    }

    repr_cols_num = 3
    repr_cols = tuple()

    def __repr__(self):
        cols = []
        for idx, col in enumerate(self.__table__.columns.keys()):
            if col in self.repr_cols or idx < self.repr_cols_num:
                cols.append(f"{col}={getattr(self, col)}")

        return f"<{self.__class__.__name__} {', '.join(cols)}>"