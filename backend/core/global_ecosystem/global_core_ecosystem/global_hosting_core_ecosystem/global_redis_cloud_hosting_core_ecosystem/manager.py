"""Read-only manager for the REDIS CLOUD Hosting Core package."""

PROVIDER_ID = "global_redis_cloud"
ECOSYSTEM_STATUS = "STRUCTURE_READY"


class RedisCloudHostingCoreManager:
    """Expose local package status without claiming a live Redis connection."""

    def status(self):
        return {
            "provider_id": PROVIDER_ID,
            "status": ECOSYSTEM_STATUS,
            "live_connection_verified": False,
        }


def get_manager():
    return RedisCloudHostingCoreManager()


def ecosystem_status():
    return get_manager().status()
