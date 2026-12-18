<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link terms_conditions. */
final class BadaBusinessCoreLinkTermsConditionsManager {
    public static function getLinkId(): string { return 'terms_conditions'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
