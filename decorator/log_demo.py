import logging

def logger():
    # 创建一个 logger
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)

    # 创建一个 handler，用于写入日志文件
    file_handler = logging.FileHandler("test_log.log")
    file_handler.setLevel(logging.DEBUG)

    #  再创建一个 handler，用于输出到控制台
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)

    # 定义 handler 的输出格式
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # 给 logger 添加 handler
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    # logger.info('This is an info message')
    # logger.debug('Debugging')
    # logger.warning('Warning exists')
    # logger.error('An error occurred')
    return logger