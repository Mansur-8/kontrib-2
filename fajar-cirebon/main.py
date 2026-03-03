from fastapi import FastAPI, Request, Depends, Form, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func
import os
import shutil
import uuid
from datetime import date, datetime, time
from typing import Optional
import io

from app.database import engine, get_db, Base
from app.models.models import Karyawan, Kode, Berita, Opini, Iklan, Listing, KirimMateri

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Manajemen Redaksi HU. Fajar Cirebon")

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# Upload directory
UPLOAD_DIR = "app/static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Company info
COMPANY_INFO = {
    "name": "HU. Fajar Cirebon",
    "address": "Jl. Pangeran Cakrabuana No.03 Cirebon",
    "phone": "(0231) 8492182",
    "email": "redaksi.fajarcirebon@gmail.com"
}


# ==================== DASHBOARD ====================
@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request, db: Session = Depends(get_db)):
    total_karyawan = db.query(Karyawan).count()
    total_berita = db.query(Berita).count()
    total_opini = db.query(Opini).count()
    total_iklan = db.query(Iklan).count()
    total_listing = db.query(Listing).count()
    total_kirim = db.query(KirimMateri).count()

    # Recent data
    recent_berita = db.query(Berita).order_by(Berita.created_at.desc()).limit(5).all()
    recent_opini = db.query(Opini).order_by(Opini.created_at.desc()).limit(5).all()

    # Honor totals
    total_honor_berita = db.query(func.sum(Berita.honor)).scalar() or 0
    total_honor_opini = db.query(func.sum(Opini.honor)).scalar() or 0
    total_point = db.query(func.sum(Berita.point)).scalar() or 0

    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "company": COMPANY_INFO,
        "total_karyawan": total_karyawan,
        "total_berita": total_berita,
        "total_opini": total_opini,
        "total_iklan": total_iklan,
        "total_listing": total_listing,
        "total_kirim": total_kirim,
        "recent_berita": recent_berita,
        "recent_opini": recent_opini,
        "total_honor_berita": total_honor_berita,
        "total_honor_opini": total_honor_opini,
        "total_point": total_point,
        "active_menu": "dashboard"
    })


# ==================== KARYAWAN ====================
@app.get("/karyawan", response_class=HTMLResponse)
async def karyawan_list(request: Request, db: Session = Depends(get_db)):
    karyawan_list = db.query(Karyawan).order_by(Karyawan.nama).all()
    return templates.TemplateResponse("karyawan.html", {
        "request": request,
        "company": COMPANY_INFO,
        "karyawan_list": karyawan_list,
        "active_menu": "karyawan"
    })


@app.post("/karyawan/tambah")
async def karyawan_tambah(
    request: Request,
    nama: str = Form(...),
    nik: str = Form(...),
    jabatan: str = Form(...),
    divisi: str = Form(""),
    tempat_lahir: str = Form(""),
    tanggal_lahir: Optional[str] = Form(None),
    jenis_kelamin: str = Form(""),
    alamat: str = Form(""),
    no_telp: str = Form(""),
    email: str = Form(""),
    tanggal_masuk: Optional[str] = Form(None),
    status: str = Form("Aktif"),
    foto: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    foto_path = None
    if foto and foto.filename:
        ext = os.path.splitext(foto.filename)[1]
        filename = f"{uuid.uuid4()}{ext}"
        foto_path = f"uploads/{filename}"
        with open(f"app/static/{foto_path}", "wb") as f:
            shutil.copyfileobj(foto.file, f)

    karyawan = Karyawan(
        nama=nama,
        nik=nik,
        jabatan=jabatan,
        divisi=divisi,
        tempat_lahir=tempat_lahir,
        tanggal_lahir=date.fromisoformat(tanggal_lahir) if tanggal_lahir else None,
        jenis_kelamin=jenis_kelamin,
        alamat=alamat,
        no_telp=no_telp,
        email=email,
        tanggal_masuk=date.fromisoformat(tanggal_masuk) if tanggal_masuk else None,
        status=status,
        foto=foto_path
    )
    db.add(karyawan)
    db.commit()
    return RedirectResponse(url="/karyawan", status_code=303)


@app.get("/karyawan/{id}/edit", response_class=HTMLResponse)
async def karyawan_edit_form(id: int, request: Request, db: Session = Depends(get_db)):
    karyawan = db.query(Karyawan).filter(Karyawan.id == id).first()
    if not karyawan:
        raise HTTPException(status_code=404, detail="Karyawan tidak ditemukan")
    return templates.TemplateResponse("karyawan_edit.html", {
        "request": request,
        "company": COMPANY_INFO,
        "karyawan": karyawan,
        "active_menu": "karyawan"
    })


@app.post("/karyawan/{id}/edit")
async def karyawan_edit(
    id: int,
    nama: str = Form(...),
    nik: str = Form(...),
    jabatan: str = Form(...),
    divisi: str = Form(""),
    tempat_lahir: str = Form(""),
    tanggal_lahir: Optional[str] = Form(None),
    jenis_kelamin: str = Form(""),
    alamat: str = Form(""),
    no_telp: str = Form(""),
    email: str = Form(""),
    tanggal_masuk: Optional[str] = Form(None),
    status: str = Form("Aktif"),
    foto: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    karyawan = db.query(Karyawan).filter(Karyawan.id == id).first()
    if not karyawan:
        raise HTTPException(status_code=404, detail="Karyawan tidak ditemukan")

    if foto and foto.filename:
        ext = os.path.splitext(foto.filename)[1]
        filename = f"{uuid.uuid4()}{ext}"
        foto_path = f"uploads/{filename}"
        with open(f"app/static/{foto_path}", "wb") as f:
            shutil.copyfileobj(foto.file, f)
        karyawan.foto = foto_path

    karyawan.nama = nama
    karyawan.nik = nik
    karyawan.jabatan = jabatan
    karyawan.divisi = divisi
    karyawan.tempat_lahir = tempat_lahir
    karyawan.tanggal_lahir = date.fromisoformat(tanggal_lahir) if tanggal_lahir else None
    karyawan.jenis_kelamin = jenis_kelamin
    karyawan.alamat = alamat
    karyawan.no_telp = no_telp
    karyawan.email = email
    karyawan.tanggal_masuk = date.fromisoformat(tanggal_masuk) if tanggal_masuk else None
    karyawan.status = status
    db.commit()
    return RedirectResponse(url="/karyawan", status_code=303)


@app.post("/karyawan/{id}/hapus")
async def karyawan_hapus(id: int, db: Session = Depends(get_db)):
    karyawan = db.query(Karyawan).filter(Karyawan.id == id).first()
    if karyawan:
        db.delete(karyawan)
        db.commit()
    return RedirectResponse(url="/karyawan", status_code=303)


# ==================== KODE ====================
@app.get("/kode", response_class=HTMLResponse)
async def kode_list(request: Request, db: Session = Depends(get_db)):
    kode_list = db.query(Kode).order_by(Kode.kode).all()
    return templates.TemplateResponse("kode.html", {
        "request": request,
        "company": COMPANY_INFO,
        "kode_list": kode_list,
        "active_menu": "kode"
    })


@app.post("/kode/tambah")
async def kode_tambah(
    kode: str = Form(...),
    keterangan: str = Form(""),
    honor: float = Form(0),
    point: float = Form(0),
    db: Session = Depends(get_db)
):
    kode_obj = Kode(kode=kode, keterangan=keterangan, honor=honor, point=point)
    db.add(kode_obj)
    db.commit()
    return RedirectResponse(url="/kode", status_code=303)


@app.post("/kode/{id}/edit")
async def kode_edit(
    id: int,
    kode: str = Form(...),
    keterangan: str = Form(""),
    honor: float = Form(0),
    point: float = Form(0),
    db: Session = Depends(get_db)
):
    kode_obj = db.query(Kode).filter(Kode.id == id).first()
    if kode_obj:
        kode_obj.kode = kode
        kode_obj.keterangan = keterangan
        kode_obj.honor = honor
        kode_obj.point = point
        db.commit()
    return RedirectResponse(url="/kode", status_code=303)


@app.post("/kode/{id}/hapus")
async def kode_hapus(id: int, db: Session = Depends(get_db)):
    kode_obj = db.query(Kode).filter(Kode.id == id).first()
    if kode_obj:
        db.delete(kode_obj)
        db.commit()
    return RedirectResponse(url="/kode", status_code=303)


# ==================== BERITA ====================
@app.get("/berita", response_class=HTMLResponse)
async def berita_list(request: Request, db: Session = Depends(get_db)):
    berita_list = db.query(Berita).order_by(Berita.tanggal.desc(), Berita.id.desc()).all()
    kode_list = db.query(Kode).order_by(Kode.kode).all()
    karyawan_list = db.query(Karyawan).filter(Karyawan.status == "Aktif").order_by(Karyawan.nama).all()
    return templates.TemplateResponse("berita.html", {
        "request": request,
        "company": COMPANY_INFO,
        "berita_list": berita_list,
        "kode_list": kode_list,
        "karyawan_list": karyawan_list,
        "active_menu": "berita"
    })


@app.post("/berita/tambah")
async def berita_tambah(
    edisi: str = Form(...),
    tanggal: str = Form(...),
    hal: str = Form(""),
    kode_id: int = Form(...),
    judul_berita: str = Form(...),
    wartawan_id: int = Form(...),
    db: Session = Depends(get_db)
):
    kode = db.query(Kode).filter(Kode.id == kode_id).first()
    honor = kode.honor if kode else 0
    point = kode.point if kode else 0

    berita = Berita(
        edisi=edisi,
        tanggal=date.fromisoformat(tanggal),
        hal=hal,
        kode_id=kode_id,
        judul_berita=judul_berita,
        wartawan_id=wartawan_id,
        honor=honor,
        point=point
    )
    db.add(berita)
    db.commit()
    return RedirectResponse(url=f"/berita?edisi={edisi}&tanggal={tanggal}&hal={hal}&kode_id={kode_id}", status_code=303)


@app.post("/berita/{id}/hapus")
async def berita_hapus(id: int, db: Session = Depends(get_db)):
    berita = db.query(Berita).filter(Berita.id == id).first()
    if berita:
        db.delete(berita)
        db.commit()
    return RedirectResponse(url="/berita", status_code=303)


# ==================== OPINI ====================
@app.get("/opini", response_class=HTMLResponse)
async def opini_list(request: Request, db: Session = Depends(get_db)):
    opini_list = db.query(Opini).order_by(Opini.tanggal.desc(), Opini.id.desc()).all()
    kode_list = db.query(Kode).order_by(Kode.kode).all()
    karyawan_list = db.query(Karyawan).filter(Karyawan.status == "Aktif").order_by(Karyawan.nama).all()
    return templates.TemplateResponse("opini.html", {
        "request": request,
        "company": COMPANY_INFO,
        "opini_list": opini_list,
        "kode_list": kode_list,
        "karyawan_list": karyawan_list,
        "active_menu": "opini"
    })


@app.post("/opini/tambah")
async def opini_tambah(
    edisi: str = Form(...),
    tanggal: str = Form(...),
    hal: str = Form(""),
    kode_id: int = Form(...),
    judul_artikel: str = Form(...),
    penulis_id: int = Form(...),
    honor: float = Form(0),
    db: Session = Depends(get_db)
):
    opini = Opini(
        edisi=edisi,
        tanggal=date.fromisoformat(tanggal),
        hal=hal,
        kode_id=kode_id,
        judul_artikel=judul_artikel,
        penulis_id=penulis_id,
        honor=honor
    )
    db.add(opini)
    db.commit()
    return RedirectResponse(url="/opini", status_code=303)


@app.post("/opini/{id}/hapus")
async def opini_hapus(id: int, db: Session = Depends(get_db)):
    opini = db.query(Opini).filter(Opini.id == id).first()
    if opini:
        db.delete(opini)
        db.commit()
    return RedirectResponse(url="/opini", status_code=303)


# ==================== IKLAN ====================
@app.get("/iklan", response_class=HTMLResponse)
async def iklan_list(request: Request, db: Session = Depends(get_db)):
    iklan_list = db.query(Iklan).order_by(Iklan.tanggal.desc(), Iklan.id.desc()).all()
    karyawan_list = db.query(Karyawan).filter(Karyawan.status == "Aktif").order_by(Karyawan.nama).all()
    return templates.TemplateResponse("iklan.html", {
        "request": request,
        "company": COMPANY_INFO,
        "iklan_list": iklan_list,
        "karyawan_list": karyawan_list,
        "active_menu": "iklan"
    })


@app.post("/iklan/tambah")
async def iklan_tambah(
    tanggal: str = Form(...),
    wartawan_id: int = Form(...),
    jenis_iklan: str = Form(...),
    ukuran: str = Form(""),
    db: Session = Depends(get_db)
):
    iklan = Iklan(
        tanggal=date.fromisoformat(tanggal),
        wartawan_id=wartawan_id,
        jenis_iklan=jenis_iklan,
        ukuran=ukuran
    )
    db.add(iklan)
    db.commit()
    return RedirectResponse(url="/iklan", status_code=303)


@app.post("/iklan/{id}/hapus")
async def iklan_hapus(id: int, db: Session = Depends(get_db)):
    iklan = db.query(Iklan).filter(Iklan.id == id).first()
    if iklan:
        db.delete(iklan)
        db.commit()
    return RedirectResponse(url="/iklan", status_code=303)


# ==================== LISTING ====================
@app.get("/listing", response_class=HTMLResponse)
async def listing_list(request: Request, db: Session = Depends(get_db)):
    listing_list = db.query(Listing).order_by(Listing.tanggal.desc(), Listing.id.desc()).all()
    karyawan_list = db.query(Karyawan).filter(Karyawan.status == "Aktif").order_by(Karyawan.nama).all()
    return templates.TemplateResponse("listing.html", {
        "request": request,
        "company": COMPANY_INFO,
        "listing_list": listing_list,
        "karyawan_list": karyawan_list,
        "active_menu": "listing"
    })


@app.post("/listing/tambah")
async def listing_tambah(
    tanggal: str = Form(...),
    wartawan_id: int = Form(...),
    judul_berita: str = Form(...),
    waktu: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    listing = Listing(
        tanggal=date.fromisoformat(tanggal),
        wartawan_id=wartawan_id,
        judul_berita=judul_berita,
        waktu=time.fromisoformat(waktu) if waktu else None
    )
    db.add(listing)
    db.commit()
    return RedirectResponse(url="/listing", status_code=303)


@app.post("/listing/{id}/edit")
async def listing_edit(
    id: int,
    tanggal: str = Form(...),
    wartawan_id: int = Form(...),
    judul_berita: str = Form(...),
    waktu: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    listing = db.query(Listing).filter(Listing.id == id).first()
    if listing:
        listing.tanggal = date.fromisoformat(tanggal)
        listing.wartawan_id = wartawan_id
        listing.judul_berita = judul_berita
        listing.waktu = time.fromisoformat(waktu) if waktu else None
        db.commit()
    return RedirectResponse(url="/listing", status_code=303)


@app.post("/listing/{id}/hapus")
async def listing_hapus(id: int, db: Session = Depends(get_db)):
    listing = db.query(Listing).filter(Listing.id == id).first()
    if listing:
        db.delete(listing)
        db.commit()
    return RedirectResponse(url="/listing", status_code=303)


# ==================== KIRIM MATERI ====================
@app.get("/kirim-materi", response_class=HTMLResponse)
async def kirim_materi_list(request: Request, db: Session = Depends(get_db)):
    kirim_list = db.query(KirimMateri).order_by(KirimMateri.tanggal.desc(), KirimMateri.id.desc()).all()
    return templates.TemplateResponse("kirim_materi.html", {
        "request": request,
        "company": COMPANY_INFO,
        "kirim_list": kirim_list,
        "active_menu": "kirim_materi"
    })


@app.post("/kirim-materi/tambah")
async def kirim_materi_tambah(
    tanggal: str = Form(...),
    waktu_selesai: Optional[str] = Form(None),
    waktu_kirim: Optional[str] = Form(None),
    keterangan: str = Form(""),
    db: Session = Depends(get_db)
):
    kirim = KirimMateri(
        tanggal=date.fromisoformat(tanggal),
        waktu_selesai=time.fromisoformat(waktu_selesai) if waktu_selesai else None,
        waktu_kirim=time.fromisoformat(waktu_kirim) if waktu_kirim else None,
        keterangan=keterangan
    )
    db.add(kirim)
    db.commit()
    return RedirectResponse(url="/kirim-materi", status_code=303)


@app.post("/kirim-materi/{id}/hapus")
async def kirim_materi_hapus(id: int, db: Session = Depends(get_db)):
    kirim = db.query(KirimMateri).filter(KirimMateri.id == id).first()
    if kirim:
        db.delete(kirim)
        db.commit()
    return RedirectResponse(url="/kirim-materi", status_code=303)


# ==================== PRINT / LAPORAN ====================
@app.get("/print", response_class=HTMLResponse)
async def print_page(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("print.html", {
        "request": request,
        "company": COMPANY_INFO,
        "active_menu": "print"
    })


@app.get("/print/berita", response_class=HTMLResponse)
async def print_berita(
    request: Request,
    tanggal_dari: Optional[str] = None,
    tanggal_sampai: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Berita)
    if tanggal_dari:
        query = query.filter(Berita.tanggal >= date.fromisoformat(tanggal_dari))
    if tanggal_sampai:
        query = query.filter(Berita.tanggal <= date.fromisoformat(tanggal_sampai))
    berita_list = query.order_by(Berita.tanggal, Berita.edisi).all()
    return templates.TemplateResponse("print_berita.html", {
        "request": request,
        "company": COMPANY_INFO,
        "berita_list": berita_list,
        "tanggal_dari": tanggal_dari,
        "tanggal_sampai": tanggal_sampai,
        "print_date": datetime.now().strftime("%d %B %Y")
    })


@app.get("/print/opini", response_class=HTMLResponse)
async def print_opini(
    request: Request,
    tanggal_dari: Optional[str] = None,
    tanggal_sampai: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Opini)
    if tanggal_dari:
        query = query.filter(Opini.tanggal >= date.fromisoformat(tanggal_dari))
    if tanggal_sampai:
        query = query.filter(Opini.tanggal <= date.fromisoformat(tanggal_sampai))
    opini_list = query.order_by(Opini.tanggal, Opini.edisi).all()
    return templates.TemplateResponse("print_opini.html", {
        "request": request,
        "company": COMPANY_INFO,
        "opini_list": opini_list,
        "tanggal_dari": tanggal_dari,
        "tanggal_sampai": tanggal_sampai,
        "print_date": datetime.now().strftime("%d %B %Y")
    })


@app.get("/print/iklan", response_class=HTMLResponse)
async def print_iklan(
    request: Request,
    tanggal_dari: Optional[str] = None,
    tanggal_sampai: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Iklan)
    if tanggal_dari:
        query = query.filter(Iklan.tanggal >= date.fromisoformat(tanggal_dari))
    if tanggal_sampai:
        query = query.filter(Iklan.tanggal <= date.fromisoformat(tanggal_sampai))
    iklan_list = query.order_by(Iklan.tanggal).all()
    return templates.TemplateResponse("print_iklan.html", {
        "request": request,
        "company": COMPANY_INFO,
        "iklan_list": iklan_list,
        "tanggal_dari": tanggal_dari,
        "tanggal_sampai": tanggal_sampai,
        "print_date": datetime.now().strftime("%d %B %Y")
    })


@app.get("/print/listing", response_class=HTMLResponse)
async def print_listing(
    request: Request,
    tanggal_dari: Optional[str] = None,
    tanggal_sampai: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Listing)
    if tanggal_dari:
        query = query.filter(Listing.tanggal >= date.fromisoformat(tanggal_dari))
    if tanggal_sampai:
        query = query.filter(Listing.tanggal <= date.fromisoformat(tanggal_sampai))
    listing_list = query.order_by(Listing.tanggal).all()
    return templates.TemplateResponse("print_listing.html", {
        "request": request,
        "company": COMPANY_INFO,
        "listing_list": listing_list,
        "tanggal_dari": tanggal_dari,
        "tanggal_sampai": tanggal_sampai,
        "print_date": datetime.now().strftime("%d %B %Y")
    })


@app.get("/print/kirim-materi", response_class=HTMLResponse)
async def print_kirim_materi(
    request: Request,
    tanggal_dari: Optional[str] = None,
    tanggal_sampai: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(KirimMateri)
    if tanggal_dari:
        query = query.filter(KirimMateri.tanggal >= date.fromisoformat(tanggal_dari))
    if tanggal_sampai:
        query = query.filter(KirimMateri.tanggal <= date.fromisoformat(tanggal_sampai))
    kirim_list = query.order_by(KirimMateri.tanggal).all()
    return templates.TemplateResponse("print_kirim_materi.html", {
        "request": request,
        "company": COMPANY_INFO,
        "kirim_list": kirim_list,
        "tanggal_dari": tanggal_dari,
        "tanggal_sampai": tanggal_sampai,
        "print_date": datetime.now().strftime("%d %B %Y")
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
