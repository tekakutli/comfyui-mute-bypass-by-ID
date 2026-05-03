# metacontroller_endpoint.py
import json
import asyncio
from aiohttp import web
import server

# Store SSE queues for each client
_sse_queues = {}

@server.PromptServer.instance.routes.get('/metacontroller/events')
async def stacker_events(request):
    """SSE endpoint - client keeps this connection open"""
    client_id = id(request)
    queue = asyncio.Queue()
    _sse_queues[client_id] = queue

    response = web.StreamResponse(
        status=200,
        reason='OK',
        headers={
            'Content-Type': 'text/event-stream',
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'Access-Control-Allow-Origin': '*'
        }
    )
    await response.prepare(request)

    try:
        while True:
            # Wait for command
            data = await queue.get()
            await response.write(f"data: {json.dumps(data)}\n\n".encode())
    except:
        pass
    finally:
        _sse_queues.pop(client_id, None)

    return response

@server.PromptServer.instance.routes.post('/metacontroller/set_mode')
async def set_stacker_mode(request):
    try:
        data = await request.json()
        node_id = data.get('node_id')
        mode = data.get('mode')

        if mode not in ['user', 'mute', 'bypass']:
            return web.json_response({'error': 'Invalid mode'}, status=400)

        # Broadcast to all connected SSE clients
        command = {'node_id': node_id, 'mode': mode}

        # Also store in case no SSE client is connected yet
        _pending_commands = getattr(set_stacker_mode, '_pending', {})
        _pending_commands[node_id] = mode
        set_stacker_mode._pending = _pending_commands

        # Send to all connected SSE clients
        for queue in _sse_queues.values():
            await queue.put(command)

        return web.json_response({'status': 'success', 'mode': mode, 'node_id': node_id})
    except Exception as e:
        return web.json_response({'error': str(e)}, status=500)


@server.PromptServer.instance.routes.get('/metacontroller/get_pending')
async def get_pending(request):
    """Fallback for clients without SSE"""
    node_id = request.query.get('node_id')
    _pending = getattr(set_stacker_mode, '_pending', {})
    if node_id and int(node_id) in _pending:
        mode = _pending.pop(int(node_id))
        return web.json_response({'mode': mode})
    return web.json_response({'mode': None})
