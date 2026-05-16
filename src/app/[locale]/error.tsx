'use client';

import { useTranslations } from 'next-intl';

export default function Error({ reset }: { reset: () => void }) {
    const t = useTranslations('common');
    
    return (
        <div>
            <h2>{t('error')}</h2>
            <button onClick={reset}>{t('tryAgain')}</button>
        </div>
    );
}
