from aiobotocore.session import get_session
import asyncio


async def main():
    async with get_session().create_client(
        "ses",
        region_name="us-east-1",
        endpoint_url="http://localhost:5000",
        aws_access_key_id="mock",
        aws_secret_access_key="mock",
    ) as ses:
        await ses.verify_domain_dkim(Domain="example.com")


if __name__ == "__main__":
    asyncio.run(main())
