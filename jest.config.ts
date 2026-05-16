import type { Config } from 'jest';

const config: Config = {
    testEnvironment: 'jsdom',
    setupFilesAfterEnv: ['<rootDir>/jest.setup.ts'],
    moduleNameMapper: {
        '^@components/(.*)$': '<rootDir>/src/components/$1',
        '^@features/(.*)$': '<rootDir>/src/features/$1',
        '^@hooks$': '<rootDir>/src/hooks/index.ts',
        '^@utils$': '<rootDir>/src/utils/index.ts',
        '^@lib$': '<rootDir>/src/lib/index.ts',
        '^@constants$': '<rootDir>/src/constants/index.ts',
        '^@constants/(.*)$': '<rootDir>/src/constants/$1',
        '^@services$': '<rootDir>/src/services/index.ts',
        '^@types/(.*)$': '<rootDir>/src/types/$1',
        '^@locale/(.*)$': '<rootDir>/src/locale/$1',
    },
    transform: {
        '^.+\\.tsx?$': 'ts-jest',
    },
};

export default config;