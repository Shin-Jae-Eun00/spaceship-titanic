import pandas as pd
import matplotlib.pyplot as plt


def load_data():
    train = pd.read_csv('C:/Users/USER/Downloads/6_sample_submission.csv_260317/train.csv')
    test = pd.read_csv('C:/Users/USER/Downloads/6_sample_submission.csv_260317/test.csv')

    data = pd.concat([train, test], ignore_index = True)

    return data


def total_count(data):
    print('전체 데이터 수 :', len(data))


def correlation_transport(data):
    temp = data.copy()

    temp['Transported'] = temp['Transported'].map({True: 1, False: 0})

    numeric = temp.select_dtypes(include = 'number')

    corr = numeric.corr()['Transported'].sort_values(ascending = False)

    print('Transported와 상관관계')
    print(corr)


def make_age_group(age):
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
    df = data.dropna(subset = ['Age', 'Transported'])

    df['age_group'] = df['Age'].apply(make_age_group)

    result = df.groupby(['age_group', 'Transported']).size().unstack()

    plt.figure(figsize = (8, 5))

    result.plot(
        kind = 'bar',
        color = ['#FF6B6B', '#4ECDC4']
    )

    plt.title('Transported by Age Group', fontsize = 14)
    plt.xlabel('Age Group')
    plt.ylabel('Number of Passengers')

    plt.xticks(rotation = 0)

    plt.grid(axis = 'y', linestyle = '--', alpha = 0.5)

    plt.legend(['Not Transported', 'Transported'])

    plt.tight_layout()
    plt.show()


def destination_age(data):
    df = data.dropna(subset = ['Age'])

    df['age_group'] = df['Age'].apply(make_age_group)

    result = df.groupby(['Destination', 'age_group']).size().unstack()

    plt.figure(figsize = (10, 6))

    result.plot(
        kind = 'bar',
        stacked = True,
        colormap = 'viridis'
    )

    plt.title('Age Distribution by Destination', fontsize = 14)
    plt.xlabel('Destination')
    plt.ylabel('Number of Passengers')

    plt.xticks(rotation = 0)

    plt.grid(axis = 'y', linestyle = '--', alpha = 0.5)

    plt.tight_layout()
    plt.show()


def main():
    data = load_data()

    total_count(data)

    correlation_transport(data)

    age_graph(data)

    destination_age(data)


if __name__ == '__main__':
    main()
