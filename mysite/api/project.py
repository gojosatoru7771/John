from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from mysite.database.db import get_db
from mysite.database.models import Project, ProjectImage
from mysite.database.schema import (
    ProjectCreate, ProjectResponse,
    ProjectImageCreate, ProjectImageResponse,
)

router = APIRouter(prefix="/projects", tags=["Projects"])
image_router = APIRouter(prefix="/project-images", tags=["Project Images"])




@router.get("/", response_model=List[ProjectResponse])
def get_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()


@router.get("/featured", response_model=List[ProjectResponse])
def get_featured_projects(db: Session = Depends(get_db)):
    return db.query(Project).filter(Project.is_featured == True).all()


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.post("/", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
def create_project(data: ProjectCreate, db: Session = Depends(get_db)):
    project = Project(**data.model_dump())
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


@router.put("/{project_id}", response_model=ProjectResponse)
def update_project(project_id: int, data: ProjectCreate, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    for key, value in data.model_dump().items():
        setattr(project, key, value)
    db.commit()
    db.refresh(project)
    return project


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(project)
    db.commit()


# ── ProjectImages ─────────────────────────────────────────────────────────────

@image_router.get("/", response_model=List[ProjectImageResponse])
def get_images(db: Session = Depends(get_db)):
    return db.query(ProjectImage).all()


@image_router.get("/{image_id}", response_model=ProjectImageResponse)
def get_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(ProjectImage).filter(ProjectImage.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    return image


@image_router.post("/", response_model=ProjectImageResponse, status_code=status.HTTP_201_CREATED)
def create_image(data: ProjectImageCreate, db: Session = Depends(get_db)):
    image = ProjectImage(**data.model_dump())
    db.add(image)
    db.commit()
    db.refresh(image)
    return image


@image_router.delete("/{image_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(ProjectImage).filter(ProjectImage.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    db.delete(image)
    db.commit()
