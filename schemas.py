from pydantic import BaseModel

#Input Schema
class BlogCreate(BaseModel):
    title: str
    content: str
    status: bool
    
    
#output schema
class BlogResponse(BaseModel):
    id: int
    title: str
    content: str
    status: bool
    
    class config:
        from_attributes = True