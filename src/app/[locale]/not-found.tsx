import { useTranslations } from 'next-intl';

export default function NotFound() {
    const t = useTranslations('common');
    
    return (
        <div>
            <h2>{t('notFound')}</h2>
        </div>
    );
}