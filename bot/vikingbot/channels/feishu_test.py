import json

import lark_oapi as lark
from lark_oapi.api.contact.v3 import *


def main():
    client = lark.Client.builder() \
        .app_id("") \
        .app_secret("") \
        .log_level(lark.LogLevel.DEBUG) \
        .build()

    request: GetUserRequest = GetUserRequest.builder() \
        .user_id("") \
        .user_id_type("open_id") \
        .build()

    response: GetUserResponse = client.contact.v3.user.get(request)

    if not response.success():
        lark.logger.error(
            f"client.contact.v3.user.get failed, code: {response.code}, msg: {response.msg}, log_id: {response.get_log_id()}, resp: \n{json.dumps(json.loads(response.raw.content), indent=4, ensure_ascii=False)}")
        return

    lark.logger.info(lark.JSON.marshal(response.data, indent=4))


if __name__ == "__main__":
    main()
