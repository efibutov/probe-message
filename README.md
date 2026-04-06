# probe-message

Simple IPC message struct. Has following fields:

1. sender: (str) component, generating the message
2. recipient: (str) addressee component
3. method: (str) name of function in recipient to activate (actualy, it's an instruction for the recipient what to do)
4. payload: dict = params for the method
5. correlation_id: str(uuid.uuid4()) - unique ID for tracking message propagation
6. timestamp: str (in format timezone.utc.isoformat)
7. version: str = "1.0" - version of the protocol (can be used for complimentary verification)
