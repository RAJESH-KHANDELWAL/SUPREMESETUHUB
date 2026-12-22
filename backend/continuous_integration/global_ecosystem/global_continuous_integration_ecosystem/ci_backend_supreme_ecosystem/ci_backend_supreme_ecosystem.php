<?php
declare(strict_types=1);

/** CI contract for the four owner-controlled Supreme Owner Admin profiles. */
final class CIBackendSupremeProfiles
{
    public const ROLE = 'SUPREME_OWNER_ADMIN';
    public const PROFILES = [
        ['user_id' => 'USR-D8F77F36D3194FA5', 'username' => 'RAJESHKHANDELWALOFFICIAL'],
        ['user_id' => 'USR-B7E009D3DA7E9D2A', 'username' => 'RAJESHKHANDELWAL'],
        ['user_id' => 'USR-3859A1C466C19F8F', 'username' => 'DRRAJESHKHANDELWALIBCOFFICIAL'],
        ['user_id' => 'USR-7AD11C3BDCCDB5F9', 'username' => 'DRRAJESHKHANDELWALIBC'],
    ];

    public static function validate(): bool
    {
        $ids = array_column(self::PROFILES, 'user_id');
        return count(self::PROFILES) === 4
            && count(array_unique($ids)) === 4
            && self::ROLE === 'SUPREME_OWNER_ADMIN';
    }
}
