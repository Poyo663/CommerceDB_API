import asyncio

from fastapi import HTTPException, status

produtosBulkhead = asyncio.Semaphore(30)

def criar_dependencia_bulkhead(semaphore: asyncio.Semaphore, timeout: float = 0.5):
    async def dependency():
        try:
            await asyncio.wait_for(semaphore.acquire(), timeout=timeout)
        except TimeoutError:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Limite de concorrencia atingido para este fluxo. Tente novamente em instantes.",
            )
        try:
            yield
        finally:
            semaphore.release()

    return dependency

produtosGuard= criar_dependencia_bulkhead(produtosBulkhead)
