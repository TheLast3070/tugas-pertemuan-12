from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = Annotated[Session, Depends(get_db)]

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None

class MatkulOut(MatkulIn):
    model_config = ConfigDict(from_attributes=True)
    id: int

@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(db: DB, sks: int | None = None, batas: int = 10):
    q = select(Matkul)
    if sks is not None:
        q = q.where(Matkul.sks == sks)
    return db.scalars(q.limit(batas)).all()

@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(m: MatkulIn, db: DB):
    ada = db.scalar(select(Matkul).where(Matkul.kode == m.kode))
    if ada:
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    baru = Matkul(**m.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru

@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, m: MatkulIn, db: DB):
    target = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not target:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    target.nama = m.nama
    target.sks = m.sks
    target.deskripsi = m.deskripsi
    db.commit()
    db.refresh(target)
    return target

@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: DB):
    target = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not target:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    db.delete(target)
    db.commit()