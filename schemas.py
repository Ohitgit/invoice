
from pydantic import BaseModel, Field, conint, constr,EmailStr
from typing import Optional
from datetime import date
from decimal import Decimal
from typing import Optional

class UserBase(BaseModel):
    
    full_name: Optional[str] = None
    email: EmailStr

class UserCreate(UserBase):
    pass

class UserRead(UserBase):
    id: int

    class Config:
        orm_mode = True



class InvoiceItemBase(BaseModel):
    counter: constr(strip_whitespace=True, max_length=128) = Field(..., description="Counter (dropdown)")
    supplier: constr(strip_whitespace=True, max_length=256) = Field(..., description="Supplier (dropdown)")
    credit_period: Optional[conint(ge=0)] = Field(None, description="Credit period (days)")

    invoice_no: constr(strip_whitespace=True, max_length=128) = Field(..., description="Invoice number")
    remark: Optional[str] = Field(None, description="Remark")

    medicine_name: constr(strip_whitespace=True, max_length=256) = Field(..., description="Medicine name")
    unit: constr(strip_whitespace=True, max_length=64) = Field(..., description="Unit (dropdown)")

    pack_cost: Decimal = Field(..., description="Pack cost (decimal)")
    pack_mrp: Decimal = Field(..., description="Pack MRP (decimal)")

    grn_date: Optional[date] = None
    po_number: int = Field(..., description="PO number")
    dl_no: Optional[int] = None
    invoice_date: Optional[date] = None
    cancellation: Optional[str] = None
    ex_date: Optional[date] = None
    batch_no: constr(strip_whitespace=True, max_length=128) = Field(..., description="Batch number")

    rec_qty: conint(ge=0) = Field(..., description="Received quantity")
    free_qty: Optional[conint(ge=0)] = Field(0, description="Free quantity")
    sheet_qty: conint(ge=0) = Field(..., description="Sheet quantity")
    qoh: conint(ge=0) = Field(..., description="Quantity on hand")

    # optional integer forms (if you need them as int)
    pack_cost_int: Optional[int] = None
    pack_mrp_int: Optional[int] = None

    disc: Optional[conint(ge=0)] = None
    total_amt: Optional[Decimal] = None

    cgst: Decimal = Field(..., description="CGST amount or percent")
    sgst: Decimal = Field(..., description="SGST amount or percent")
    igst: Optional[Decimal] = None

    total_mrp: Optional[Decimal] = None

    class Config:
        orm_mode = True


# Schema used when creating a new item
class InvoiceItemCreate(InvoiceItemBase):
    pass


# Schema used when updating (all fields optional except those you want to enforce)
class InvoiceItemUpdate(BaseModel):
    counter: Optional[str] = None
    supplier: Optional[str] = None
    credit_period: Optional[int] = None

    invoice_no: Optional[str] = None
    remark: Optional[str] = None

    medicine_name: Optional[str] = None
    unit: Optional[str] = None

    pack_cost: Optional[Decimal] = None
    pack_mrp: Optional[Decimal] = None

    grn_date: Optional[date] = None
    po_number: Optional[int] = None
    dl_no: Optional[int] = None
    invoice_date: Optional[date] = None
    cancellation: Optional[str] = None
    ex_date: Optional[date] = None
    batch_no: Optional[str] = None

    rec_qty: Optional[int] = None
    free_qty: Optional[int] = None
    sheet_qty: Optional[int] = None
    qoh: Optional[int] = None

    pack_cost_int: Optional[int] = None
    pack_mrp_int: Optional[int] = None

    disc: Optional[int] = None
    total_amt: Optional[Decimal] = None

    cgst: Optional[Decimal] = None
    sgst: Optional[Decimal] = None
    igst: Optional[Decimal] = None

    total_mrp: Optional[Decimal] = None

    class Config:
        orm_mode = True


# Schema returned to clients
class InvoiceItemOut(InvoiceItemBase):
    id: int
