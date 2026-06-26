from scraper import parsing_urls
from parser import parsing_info

import logger_config
import argparse
import logging


def main():

    logging.info("The program has started")
    print("The program has started")

    try:

        parser = argparse.ArgumentParser()

        parser.add_argument(
            "--mode",
            type=str,
            default="full"
        )

        args = parser.parse_args()

        logging.info(f"Selected mode: {args.mode}")

        if args.mode == "scrape":

            logging.info("Starting link parsing")
            print("Starting link parsing")

            parsing_urls()

        elif args.mode == "parse":

            logging.info("Starting book data parsing")
            print("Starting book data parsing")

            parsing_info()

        elif args.mode == "full":

            logging.info("Starting full parsing")
            print("Starting full parsing")

            parsing_urls()
            parsing_info()

        else:

            logging.error(f"Unknown mode: {args.mode}")

            print("Unknown mode")

    except KeyboardInterrupt:

        logging.warning("\nParsing stopped by the user")

        print("\nParsing stopped by the user")

    except Exception as e:

        logging.error(f"\nCritical error: {e}")

        print(f"\nError: {e}")

    finally:

        logging.info("The program has finished")

        print("The program has finished")


if __name__ == "__main__":
    main()

