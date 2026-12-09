from sqlalchemy.orm import Session

from src.dtos.conductores_dto import ConductoresResponseDTO, CreateConductoresDTO
from src.mappers.conductores_mapper import to_conductores_response
from src.repositories.conductores_repository import ConductoresRepository
from src.utils.errors import ConflictError, NotFoundError


class ConductoresService:
    def __init__(self, db: Session):
        self.repo = ConductoresRepository(db)

    def list_all(self) -> list[ConductoresResponseDTO]:
        return [to_conductores_response(c) for c in self.repo.list_all()]

    def get_by_id(self, conductor_id: int) -> ConductoresResponseDTO:
        conductor = self.repo.get_by_id(conductor_id)
        if conductor is None:
            raise NotFoundError(f"No existe el conductor {conductor_id}")
        return to_conductores_response(conductor)