from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from db import get_db
from models import RFP
from schema import RFPCreate, RFPUpdate, RFPResponse

router = APIRouter(
    prefix="/rfps",
    tags=["RFPs"]
)


# CREATE an RFP
@router.post(
    "/",
    response_model=RFPResponse,
    status_code=status.HTTP_201_CREATED
)
def create_rfp(
    rfp_data: RFPCreate,
    db: Session = Depends(get_db)
):
    new_rfp = RFP(**rfp_data.model_dump())

    db.add(new_rfp)
    db.commit()
    db.refresh(new_rfp)

    return new_rfp


# READ all RFPs
@router.get("/", response_model=list[RFPResponse])
def get_all_rfps(db: Session = Depends(get_db)):
    return db.query(RFP).order_by(RFP.id).all()


# READ one RFP
@router.get("/{rfp_id}", response_model=RFPResponse)
def get_rfp(rfp_id: int, db: Session = Depends(get_db)):
    rfp = db.get(RFP, rfp_id)

    if rfp is None:
        raise HTTPException(
            status_code=404,
            detail="RFP not found"
        )

    return rfp


# UPDATE an RFP
@router.put("/{rfp_id}", response_model=RFPResponse)
def update_rfp(
    rfp_id: int,
    rfp_data: RFPUpdate,
    db: Session = Depends(get_db)
):
    rfp = db.get(RFP, rfp_id)

    if rfp is None:
        raise HTTPException(
            status_code=404,
            detail="RFP not found"
        )

    for field, value in rfp_data.model_dump().items():
        setattr(rfp, field, value)

    db.commit()
    db.refresh(rfp)

    return rfp


# DELETE an RFP
@router.delete(
    "/{rfp_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_rfp(rfp_id: int, db: Session = Depends(get_db)):
    rfp = db.get(RFP, rfp_id)

    if rfp is None:
        raise HTTPException(
            status_code=404,
            detail="RFP not found"
        )

    db.delete(rfp)
    db.commit()