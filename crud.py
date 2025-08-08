from sqlalchemy.orm import Session
import models, schemas

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(full_name=user.full_name,email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_users(db: Session):
 
    return db.query(models.User).all()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def delete_user(db: Session, user_id: int):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
    return user




def create_grn(db: Session, invoice: schemas.InvoiceItemCreate):
    db_invoice = models.InvoiceItem(
        counter=invoice.counter,
        supplier=invoice.supplier,
        credit_period=invoice.credit_period,
        invoice_no=invoice.invoice_no,
        remark=invoice.remark,
        medicine_name=invoice.medicine_name,
        unit=invoice.unit,
        pack_cost=invoice.pack_cost,
        pack_mrp=invoice.pack_mrp,
        grn_date=invoice.grn_date,
        po_number=invoice.po_number,
        dl_no=invoice.dl_no,
        invoice_date=invoice.invoice_date,
        cancellation=invoice.cancellation,
        ex_date=invoice.ex_date,
        batch_no=invoice.batch_no,
        rec_qty=invoice.rec_qty,
        free_qty=invoice.free_qty,
        sheet_qty=invoice.sheet_qty,
        qoh=invoice.qoh,
        pack_cost_int=invoice.pack_cost_int,
        pack_mrp_int=invoice.pack_mrp_int,
        disc=invoice.disc,
        total_amt=invoice.total_amt,
        cgst=invoice.cgst,
        sgst=invoice.sgst,
        igst=invoice.igst,
        total_mrp=invoice.total_mrp
    )
    db.add(db_invoice)
    db.commit()
    db.refresh(db_invoice)
    return db_invoice


def get_grn(db: Session):
 
    return db.query(models.InvoiceItem).all()