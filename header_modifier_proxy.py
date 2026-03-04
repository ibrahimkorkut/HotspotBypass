# header_modifier_proxy.py
from mitmproxy import http, options
from mitmproxy.tools.dump import DumpMaster
import asyncio


class HeaderModifier:
    def request(self, flow: http.HTTPFlow) -> None:
        # Headers to mimic a mobile browser (e.g., Chrome on Android)
        mobile_user_agent = (
            "Mozilla/5.0 (Linux; Android 13; SM-G991B) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/112.0.0.0 Mobile Safari/537.36"
        )

        # Set the User-Agent to a mobile one
        flow.request.headers["User-Agent"] = mobile_user_agent

        # Remove headers that might identify tethering
        if "X-Forwarded-For" in flow.request.headers:
            del flow.request.headers["X-Forwarded-For"]
        if "Via" in flow.request.headers:
            del flow.request.headers["Via"]

        print(f"Modified headers for: {flow.request.pretty_host}")


async def run_proxy():
    # Configure the proxy to listen on port 8089
    opts = options.Options(listen_host="127.0.0.1", listen_port=8089)
    m = DumpMaster(opts, with_termlog=False, with_dumper=False)
    m.addons.add(HeaderModifier())
    await m.run()


if __name__ == "__main__":
    try:
        asyncio.run(run_proxy())
    except KeyboardInterrupt:
        print("Proxy stopped.")
