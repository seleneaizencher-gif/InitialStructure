from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.dtos.conductores_dto import ConductoresResponseDTO, CreateConductoresDTO
from src.mappers.conductores_mapper import to_conductores_response
from src.repositories.conductores_repository import ConductoresRepository
from src.utils.errors import BadRequestError, ConflictError, NotFoundError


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

    def create(self, dto: CreateConductoresDTO) -> ConductoresResponseDTO:
        licencia = "".join(dto.licencia.split()).replace("-", "").upper()
        if not licencia:
            raise BadRequestError("La licencia debe contener algún carácter distinto de espacios y guiones")

        mensaje_duplicado = f"Ya existe un conductor con la licencia {licencia}"
        if self.repo.get_by_licencia(licencia) is not None:
            raise ConflictError(mensaje_duplicado)

        try:
            conductor = self.repo.create(nombre=dto.nombre.strip(), licencia=licencia)
        except IntegrityError as error:
            diagnostico = getattr(error.orig, "diag", None)
            if getattr(diagnostico, "constraint_name", None) == "conductores_licencia_key":
                raise ConflictError(mensaje_duplicado) from error
            raise

        return to_conductores_response(conductor)
