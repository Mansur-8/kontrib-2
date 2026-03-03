from sqlalchemy import Column, Integer, String, Date, DateTime, Float, Text, ForeignKey, Time
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Karyawan(Base):
    __tablename__ = "karyawan"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), nullable=False)
    nik = Column(String(20), unique=True, nullable=False)
    jabatan = Column(String(100), nullable=False)
    divisi = Column(String(100))
    tempat_lahir = Column(String(100))
    tanggal_lahir = Column(Date)
    jenis_kelamin = Column(String(10))
    alamat = Column(Text)
    no_telp = Column(String(20))
    email = Column(String(100))
    tanggal_masuk = Column(Date)
    status = Column(String(20), default="Aktif")
    foto = Column(String(255))
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    berita = relationship("Berita", back_populates="wartawan_rel")
    opini = relationship("Opini", back_populates="penulis_rel")
    iklan = relationship("Iklan", back_populates="wartawan_rel")
    listing = relationship("Listing", back_populates="wartawan_rel")


class Kode(Base):
    __tablename__ = "kode"

    id = Column(Integer, primary_key=True, index=True)
    kode = Column(String(20), unique=True, nullable=False)
    keterangan = Column(String(200))
    honor = Column(Float, default=0)
    point = Column(Float, default=0)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    berita = relationship("Berita", back_populates="kode_rel")
    opini = relationship("Opini", back_populates="kode_rel")


class Berita(Base):
    __tablename__ = "berita"

    id = Column(Integer, primary_key=True, index=True)
    edisi = Column(String(50), nullable=False)
    tanggal = Column(Date, nullable=False)
    hal = Column(String(20))
    kode_id = Column(Integer, ForeignKey("kode.id"))
    judul_berita = Column(String(500), nullable=False)
    wartawan_id = Column(Integer, ForeignKey("karyawan.id"))
    honor = Column(Float, default=0)
    point = Column(Float, default=0)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    kode_rel = relationship("Kode", back_populates="berita")
    wartawan_rel = relationship("Karyawan", back_populates="berita")


class Opini(Base):
    __tablename__ = "opini"

    id = Column(Integer, primary_key=True, index=True)
    edisi = Column(String(50), nullable=False)
    tanggal = Column(Date, nullable=False)
    hal = Column(String(20))
    kode_id = Column(Integer, ForeignKey("kode.id"))
    judul_artikel = Column(String(500), nullable=False)
    penulis_id = Column(Integer, ForeignKey("karyawan.id"))
    honor = Column(Float, default=0)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    kode_rel = relationship("Kode", back_populates="opini")
    penulis_rel = relationship("Karyawan", back_populates="opini")


class Iklan(Base):
    __tablename__ = "iklan"

    id = Column(Integer, primary_key=True, index=True)
    tanggal = Column(Date, nullable=False)
    wartawan_id = Column(Integer, ForeignKey("karyawan.id"))
    jenis_iklan = Column(String(50), nullable=False)  # ADV/Iklan/Oplah
    ukuran = Column(String(100))
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    wartawan_rel = relationship("Karyawan", back_populates="iklan")


class Listing(Base):
    __tablename__ = "listing"

    id = Column(Integer, primary_key=True, index=True)
    tanggal = Column(Date, nullable=False)
    wartawan_id = Column(Integer, ForeignKey("karyawan.id"))
    judul_berita = Column(String(500), nullable=False)
    waktu = Column(Time)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    wartawan_rel = relationship("Karyawan", back_populates="listing")


class KirimMateri(Base):
    __tablename__ = "kirim_materi"

    id = Column(Integer, primary_key=True, index=True)
    tanggal = Column(Date, nullable=False)
    waktu_selesai = Column(Time)
    waktu_kirim = Column(Time)
    keterangan = Column(String(50))  # Cetak/Tidak Cetak
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
