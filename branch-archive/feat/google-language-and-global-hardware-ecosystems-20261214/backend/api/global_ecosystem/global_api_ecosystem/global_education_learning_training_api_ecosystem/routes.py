"""Read-only FastAPI routes for the global education taxonomy."""
from fastapi import APIRouter, HTTPException, Query
from .service import EducationLearningTrainingAPIService
router=APIRouter(prefix="/education-learning-training",tags=["GLOBAL EDUCATION LEARNING TRAINING API ECOSYSTEM"])
service=EducationLearningTrainingAPIService()
@router.get("/status")
def status(): return service.status()
@router.get("/domains")
def domains():
    items=service.domains(); return {"success":True,"count":len(items),"domains":items}
@router.get("/domains/{domain_id}")
def domain(domain_id:str):
    item=service.domain(domain_id)
    if item is None: raise HTTPException(status_code=404,detail={"error":"DOMAIN_NOT_FOUND","domain_id":domain_id})
    return {"success":True,"domain":item}
@router.get("/subdomains")
def subdomains(domain_id:str|None=None):
    items=service.subdomains(domain_id); return {"success":True,"count":len(items),"subdomains":items}
@router.get("/subdomains/{subdomain_id}")
def subdomain(subdomain_id:str):
    item=service.subdomain(subdomain_id)
    if item is None: raise HTTPException(status_code=404,detail={"error":"SUBDOMAIN_NOT_FOUND","subdomain_id":subdomain_id})
    return {"success":True,"subdomain":item}
@router.get("/search")
def search(q:str=Query(min_length=1,max_length=120)):
    items=service.search(q); return {"success":True,"query":q,"count":len(items),"results":items}
@router.get("/stages")
def stages(): return {"success":True,"items":service.stages()}
@router.get("/delivery-modes")
def delivery_modes(): return {"success":True,"items":service.delivery_modes()}
@router.get("/assessments")
def assessments(): return {"success":True,"items":service.assessments()}
@router.get("/qualifications")
def qualifications(): return {"success":True,"items":service.qualifications()}
@router.get("/institutions")
def institutions(): return {"success":True,"items":service.institutions()}
@router.get("/competencies")
def competencies(): return {"success":True,"items":service.competencies()}
@router.get("/standards")
def standards(): return {"success":True,**service.standards()}
@router.get("/regions")
def regions(): return {"success":True,"regions":service.regions()}
@router.get("/alphabetical-index")
def alphabetical_index(): return {"success":True,"items":service.alphabetical_index()}
@router.get("/summary")
def summary(): return {"success":True,**service.summary()}
