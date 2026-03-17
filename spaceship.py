import pandas as pd  # 데이터 분석을 위한 라이브러리
import matplotlib.pyplot as plt  # 그래프를 그리기 위한 라이브러리


def load_data():
    # CSV 파일을 읽어서 데이터프레임으로 저장
    train = pd.read_csv('C:/Users/USER/Downloads/6_sample_submission.csv_260317/train.csv')
    test = pd.read_csv('C:/Users/USER/Downloads/6_sample_submission.csv_260317/test.csv')

    # train과 test 데이터를 하나로 합침 (행 방향으로 이어붙임)
    data = pd.concat([train, test], ignore_index=True)

    return data  # 합친 데이터 반환


def total_count(data):
    # 전체 데이터 개수 출력
    print('전체 데이터 수 :', len(data))


def correlation_transport(data):
    # 원본 데이터를 건드리지 않기 위해 복사
    temp = data.copy()

    # True/False 값을 숫자(1/0)로 변환
    temp['Transported'] = temp['Transported'].map({True: 1, False: 0})

    # 숫자형 데이터만 선택
    numeric = temp.select_dtypes(include='number')

    # Transported와 다른 변수들 간의 상관관계 계산
    corr = numeric.corr()['Transported'].sort_values(ascending=False)

    print('Transported와 상관관계')
    print(corr)


def make_age_group(age):
    # 나이를 기준으로 연령대 그룹을 나눔
    if age < 20:
        return '10대'
    elif age < 30:
        return '20대'
    elif age < 40:
        return '30대'
    elif age < 50:
        return '40대'
    elif age < 60:
        return '50대'
    elif age < 70:
        return '60대'
    else:
        return '70대'


def age_graph(data):
    # Age와 Transported 값이 없는 행 제거
    df = data.dropna(subset=['Age', 'Transported'])

    # 나이를 연령대로 변환해서 새로운 컬럼 생성
    df['age_group'] = df['Age'].apply(make_age_group)

    # 연령대 + Transported 기준으로 그룹화 후 개수 세기
    result = df.groupby(['age_group', 'Transported']).size().unstack()

    # 그래프 크기 설정
    plt.figure(figsize=(8, 5))

    # 막대 그래프 생성
    result.plot(
        kind='bar',
        color=['#FF6B6B', '#4ECDC4']
    )

    # 그래프 제목 및 축 설정
    plt.title('Transported by Age Group', fontsize=14)
    plt.xlabel('Age Group')
    plt.ylabel('Number of Passengers')

    # x축 글자 회전 방지
    plt.xticks(rotation=0)

    # y축 기준 점선 그리드 추가
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    # 범례 이름 설정
    plt.legend(['Not Transported', 'Transported'])

    # 그래프 레이아웃 자동 정리
    plt.tight_layout()

    # 그래프 출력 (이거 없으면 안 뜸!)
    plt.show()


def destination_age(data):
    # Age 값이 없는 행 제거
    df = data.dropna(subset=['Age'])

    # 나이를 연령대로 변환
    df['age_group'] = df['Age'].apply(make_age_group)

    # 목적지와 연령대 기준으로 그룹화
    result = df.groupby(['Destination', 'age_group']).size().unstack()

    # 그래프 크기 설정
    plt.figure(figsize=(10, 6))

    # 누적 막대 그래프 생성
    result.plot(
        kind='bar',
        stacked=True,  # 누적 그래프
        colormap='viridis'
    )

    # 제목 및 축 설정
    plt.title('Age Distribution by Destination', fontsize=14)
    plt.xlabel('Destination')
    plt.ylabel('Number of Passengers')

    # x축 글자 회전 방지
    plt.xticks(rotation=0)

    # y축 그리드 추가
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    # 레이아웃 정리
    plt.tight_layout()

    # 그래프 출력
    plt.show()


def main():
    # 데이터 불러오기
    data = load_data()

    # 전체 데이터 개수 확인
    total_count(data)

    # 상관관계 분석
    correlation_transport(data)

    # 나이별 그래프 출력
    age_graph(data)

    # 목적지별 나이 분포 그래프 출력
    destination_age(data)


# 이 파일을 직접 실행할 때만 main() 실행
if __name__ == '__main__':
    main()