from typing import Literal  # noqa: F401

from pydantic import BaseModel, Field  # noqa: F401


# ----------------------------------------------------------------- PRÁCTICA 2
class CreateViajeSchema(BaseModel):
    # TODO: lo que manda el cliente en POST /api/viajes/, con sus validaciones (422):
    #   - pasajero_id y metodo_pago_id: enteros
    pasajero_id: int
    metodo_pago_id: int
    #   - categoria: solo "economico", "confort" o "premium"   (pista: Literal)
    categoria: Literal["economico" , "confort" , "premium"]
    #   - origen y destino: texto, mínimo 2 caracteres
    origen: str = Field(min_length = 2)
    destino: str = Field(min_length = 2)
    #   - distancia_km: número mayor a 0 y hasta 200
    distancia_km: float = Field(gt=0 , le=200)
