import socket,sys
sys.dont_write_bytecode=True
def denied(*a,**k): raise OSError("MANUS-12 network denied")
socket.create_connection=denied
socket.socket.connect=denied
socket.socket.connect_ex=denied
