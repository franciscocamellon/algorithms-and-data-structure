"""
Exercicio 10 - Produtor/Consumidor com asyncio.Queue.

Cenario: sensor de batimentos cardiacos (produtor) -> monitor (consumidor).
A fila (maxsize=10) aplica "back-pressure" automaticamente: se o
consumidor atrasa, o produtor fica bloqueado no put() ate abrir espaco.

Encerramento elegante:
  - Apos 10s, cancelamos ambas as tarefas.
  - Tratamos asyncio.CancelledError para sair limpo.
"""

import asyncio
import random


LIMITE_ALERTA = 120
DURACAO = 10          # segundos


async def sensor(fila: asyncio.Queue) -> None:
    """Produz batimentos cada 0.5s."""
    try:
        while True:
            batimento = random.randint(40, 180)
            await fila.put(batimento)
            print(f"[SENSOR]  enviou {batimento} (fila={fila.qsize()})")
            await asyncio.sleep(0.5)
    except asyncio.CancelledError:
        print("[SENSOR]  encerrando")
        raise


async def monitor(fila: asyncio.Queue) -> None:
    """Consome batimentos e alerta quando > 120."""
    try:
        while True:
            batimento = await fila.get()
            if batimento > LIMITE_ALERTA:
                print(f"[MONITOR] ALERTA: Batimento em {batimento}!")
            else:
                print(f"[MONITOR] Normal: {batimento}")
            fila.task_done()
            # Processamento leve: deixa o sensor estabelecer o ritmo.
            await asyncio.sleep(0.1)
    except asyncio.CancelledError:
        print("[MONITOR] encerrando")
        raise


async def main() -> None:
    fila: asyncio.Queue = asyncio.Queue(maxsize=10)

    tarefas = [
        asyncio.create_task(sensor(fila),  name="sensor"),
        asyncio.create_task(monitor(fila), name="monitor"),
    ]

    # Roda por DURACAO segundos e depois encerra.
    await asyncio.sleep(DURACAO)

    print("\n>>> Tempo esgotado, encerrando tarefas...")
    for t in tarefas:
        t.cancel()

    # return_exceptions=True impede que CancelledError interrompa o
    # gather; garante que esperamos ambas terminarem.
    await asyncio.gather(*tarefas, return_exceptions=True)
    print("Finalizado com sucesso.")


if __name__ == "__main__":
    asyncio.run(main())
