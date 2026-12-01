<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link business_coaching_program. */
final class BadaBusinessCoreLinkBusinessCoachingProgramManager {
    public static function getLinkId(): string { return 'business_coaching_program'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
