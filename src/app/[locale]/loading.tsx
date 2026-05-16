import { useTranslations } from 'next-intl';

export default function Loading() {
    const t = useTranslations('common');
    
    return (
        <div style={{ padding: '20px', textAlign: 'center' }}>
            <h2>{t('loading')}</h2>
        </div>
    );
}
