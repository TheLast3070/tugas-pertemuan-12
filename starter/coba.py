from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    # Nomor 2: Cetak mata kuliah ber-SKS 3 urut nama
    print("=== Mata Kuliah SKS 3 (Urut Nama) ===")
    q = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for m in db.scalars(q).all():
        print(f"{m.kode} - {m.nama} ({m.sks} SKS)")

    # Nomor 3: Tambah satu mata kuliah baru
    print("\n=== Tambah Mata Kuliah Baru ===")
    ada = db.scalar(select(Matkul).where(Matkul.kode == "IF25-21030"))
    if ada is None:
        baru = Matkul(kode="IF25-21030", nama="Kecerdasan Buatan", sks=3)
        db.add(baru)
        db.commit()
        db.refresh(baru)
        print("Berhasil ditambahkan:", baru.id, baru.kode, baru.nama)
    else:
        print("Data sudah ada di database:", ada.id, ada.kode, ada.nama)