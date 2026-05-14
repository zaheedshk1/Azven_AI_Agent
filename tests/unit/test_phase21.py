import os
import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.ingestion.models.ingestion_models import FileType, ExtractionStatus

client = TestClient(app)

@pytest.fixture
def sample_dxf(tmp_path):
    dxf_path = tmp_path / "test_plan.dxf"
    # Create a dummy DXF file
    import ezdxf
    doc = ezdxf.new()
    msp = doc.modelspace()
    msp.add_line((0, 0), (10, 0), dxfattribs={'layer': 'WALLS'})
    msp.add_text("LIVING ROOM", dxfattribs={'layer': 'LABELS'}).set_placement((5, 5))
    doc.saveas(str(dxf_path))
    return str(dxf_path)

@pytest.fixture
def sample_image(tmp_path):
    img_path = tmp_path / "floorplan.png"
    from PIL import Image
    img = Image.new('RGB', (1000, 1000), color = (255, 255, 255))
    img.save(str(img_path))
    return str(img_path)

@pytest.fixture
def sample_pdf(tmp_path):
    pdf_path = tmp_path / "test_doc.pdf"
    import fitz
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((50, 50), "LIVING ROOM")
    doc.save(str(pdf_path))
    doc.close()
    return str(pdf_path)

def test_ingestion_dxf(sample_dxf):
    with open(sample_dxf, "rb") as f:
        response = client.post("/ingestion/upload", files={"file": ("test_plan.dxf", f, "application/dxf")})
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == ExtractionStatus.COMPLETED
    assert data["report"]["entities_extracted"] >= 2
    assert any("IfcWall" in trace for trace in data["report"]["reasoning_traces"])

def test_ingestion_image(sample_image):
    with open(sample_image, "rb") as f:
        response = client.post("/ingestion/upload", files={"file": ("floorplan.png", f, "image/png")})
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == ExtractionStatus.COMPLETED
    assert data["report"]["metadata"]["file_type"] == FileType.IMAGE
    assert data["report"]["rooms_detected"] >= 1
    assert any("pixel-to-mm" in trace for trace in data["report"]["reasoning_traces"])

def test_ingestion_pdf(sample_pdf):
    with open(sample_pdf, "rb") as f:
        response = client.post("/ingestion/upload", files={"file": ("test_doc.pdf", f, "application/pdf")})
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == ExtractionStatus.COMPLETED
    assert data["report"]["metadata"]["file_type"] == FileType.PDF
    assert data["report"]["entities_extracted"] >= 1

def test_ingestion_history():
    response = client.get("/ingestion/history")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_ingestion_status_invalid():
    response = client.get("/ingestion/status/non-existent-job")
    assert response.status_code == 404

if __name__ == "__main__":
    pytest.main([__file__])
